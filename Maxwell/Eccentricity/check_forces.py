"""Reproduce the stress integral and the 11th–13th radial-field harmonics from Maxwell exports."""
from pathlib import Path
from zipfile import ZipFile
import csv
import numpy as np

DATA = Path(__file__).resolve().parent / "Results"
R = 1.258  # m, stator-centred sampling circle
L = 0.372857143  # m, effective axial length
MU0 = 4e-7 * np.pi

def read_export(name, pattern):
    local = DATA / name
    if local.exists():
        return local.read_bytes()
    with ZipFile(next(DATA.glob(pattern))) as archive:
        return archive.read(name)

def compute(offset_mm):
    raw = read_export(f"airgap_e{round(100*offset_mm):03d}.fld", "ECC_Fields_v3*.zip")
    x, y, _, bx, by, _ = np.loadtxt(raw.splitlines(), skiprows=1).T
    theta = np.arange(3600) * np.pi / 1800
    c, s = np.cos(theta), np.sin(theta)
    if len(x) != len(theta) or not np.allclose([x,y], [R*c,R*s], atol=1e-8):
        raise ValueError("Unexpected Maxwell field sampling grid")
    br, bt = bx*c + by*s, -bx*s + by*c
    tr, tt = (br**2 - bt**2)/(2*MU0), br*bt/MU0
    fx = 2*np.pi*R*L*np.mean(tr*c - tt*s)
    fy = 2*np.pi*R*L*np.mean(tr*s + tt*c)
    peak = 2*np.abs(np.fft.rfft(br))/len(br)
    return fx, fy, *peak[11:14], np.max(np.abs(br)), np.max(np.hypot(bx,by)), np.max(tr)/1000

if __name__ == "__main__":
    forces = read_export("force_N.csv", "ECC_Export_v2*.zip").decode("utf-8-sig")
    with (DATA/"force_crosscheck.csv").open("w", newline="") as out:
        writer = csv.writer(out)
        writer.writerow(["offset_mm","native_Fx_N","relative_difference_pct","integral_Fx_N","integral_Fy_N",
                         "B11_T","B12_T","B13_T","peak_abs_Br_T","peak_B_T","max_radial_stress_kPa"])
        for row in csv.DictReader(forces.splitlines()):
            offset, native = float(row["ecc_mm"]), float(row["Fx_N"])
            vals = compute(offset)
            diff = 100*abs(vals[0]/native - 1) if offset else ""
            writer.writerow([offset, native, diff, *vals])
