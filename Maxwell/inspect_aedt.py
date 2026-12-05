"""Read an AEDT text archive without connecting to or changing the solver."""
import argparse
import hashlib
import json
import re
from collections import Counter
from pathlib import Path


def blocks(text, name):
    pattern = rf"(?ms)^([\t ]*)\$begin '{re.escape(name)}'\r?\n.*?^\1\$end '{re.escape(name)}'"
    return [m.group() for m in re.finditer(pattern, text)]


def properties(block):
    lines = block.splitlines()
    indent = len(lines[0]) - len(lines[0].lstrip()) + 1
    result = dict(re.findall(rf"(?m)^\t{{{indent}}}([^\s=][^=\r\n]*?)=(.*?)\r?$", block))
    for key, refs in re.findall(rf"(?m)^\t{{{indent}}}(Objects|Edges)\(([^)]*)\)", block):
        result[key] = [int(item.strip()) for item in refs.split(',') if item.strip()]
    return result


def value(text, key):
    match = re.search(rf"(?m)^\s*{re.escape(key)}=(.*?)\r?$", text)
    return match.group(1).strip("'") if match else None


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def inspect(path, before=None):
    raw = path.read_bytes()
    text = raw.decode('utf-8-sig')
    model, = blocks(text, 'Maxwell2DModel')
    boundary, = blocks(model, 'Boundaries')
    coils = []
    windings = []
    for match in re.finditer(r"(?m)^\t{4}\$begin '([^']+)'", boundary):
        name = match.group(1)
        block, = blocks(boundary, name)
        kind = value(block, 'BoundType')
        if kind == 'Coil':
            coils.append({'name': name, **properties(block)})
        elif kind == 'Winding Group':
            windings.append({'name': name, **properties(block)})
    parts = []
    for part in blocks(model, 'GeometryPart'):
        attrs = blocks(part, 'Attributes')
        if attrs:
            props = properties(attrs[0])
            material = value(attrs[0], 'MaterialValue').strip('"')
            if material:
                parts.append({'name': value(attrs[0], 'Name'), 'material': material,
                              'solve_inside': props.get('SolveInside')})
    variables = dict(re.findall(r"VariableProp\('([^']+)', 'UD', '', '([^']+)'\)", model))
    result = {
        'file_name': path.name, 'sha256': hashlib.sha256(raw).hexdigest(),
        'model': value(model, 'Name'), 'solution_type': value(model, 'SolutionType'),
        'geometry_mode': value(model, 'GeometryMode'), 'model_depth': value(model, 'ModelDepth'),
        'variables': variables, 'multiplier': value(model, 'Multiplier'),
        'sector_angle_deg_from_fractions': 360 / float(variables['fractions']),
        'material_parts': parts, 'coil_count': len(coils),
        'coil_count_by_winding_id': dict(Counter(c['Winding'] for c in coils)),
        'coil_polarities_by_winding_id': {w: dict(Counter(c['PolarityType'] for c in coils if c['Winding'] == w))
                                          for w in sorted({c['Winding'] for c in coils})},
        'coils': coils, 'windings': windings,
        'boundary_conditions': {n: properties(blocks(boundary, n)[0])
                                for n in ['VectorPotential1', 'Independent1', 'Dependent1']},
        'motion': {n: blocks(model, n)[0].splitlines()[1:-1] for n in ['MotionSetup1', 'Moving1']},
        'analysis_setup': properties(blocks(model, 'Setup1')[0]),
        'mesh_operations': {n: properties(blocks(model, n)[0]) for n in ['SurfApprox_Main', 'CylindricalGap1']},
        'core_loss_object_ids_archive_line': re.search(r'CoreLossObjectIDs\[.*?\]', model).group(),
        'output_Pcu_expression': re.search(r"Pcu\(ID=.*", model).group().strip(),
        'scope': 'Archive inspection only. Does not establish GUI validation, mesh quality, license eligibility or a solved field.',
    }
    if before:
        old = before.read_text(encoding='utf-8-sig')
        result['rmxprt_preservation'] = []
        for old_block, new_block in zip(blocks(old, 'RMxprtDesign'), blocks(text, 'RMxprtDesign'), strict=True):
            result['rmxprt_preservation'].append({
                'name': value(old_block, 'Name'), 'identical_text': old_block == new_block,
                'before_sha256_normalized_text': digest(old_block),
                'after_sha256_normalized_text': digest(new_block),
            })
    return result


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('project', type=Path)
    parser.add_argument('--before', type=Path)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = inspect(args.project, args.before)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps({key: result[key] for key in ['model', 'model_depth', 'coil_count', 'coil_count_by_winding_id', 'rmxprt_preservation'] if key in result}, indent=2))
