import math
import os

from orbit_tool import constants as C
from orbit_tool.cad_export import export_dxf, export_technical_svg
from orbit_tool.forces import ObjectSpec
from orbit_tool.launch import LaunchConfig
from orbit_tool.planet import Planet
from orbit_tool.simulate import SimulationConfig, run_simulation


def test_technical_svg_export(tmp_path):
    p = Planet.from_parameters(name="Test", R=C.EARTH_MEAN_RADIUS, M=C.EARTH_MASS)
    r0 = p.radius + 400e3
    vc = math.sqrt(p.mu / r0)
    cfg = SimulationConfig(
        planet=p,
        launch=LaunchConfig(altitude=400e3, azimuth_deg=0, elevation_deg=0, speed=1.05 * vc),
        obj=ObjectSpec(mass=1.0, radius=0.0),
        revolutions=1,
        method="dop853",
        n_samples=400,
    )
    res = run_simulation(cfg)
    out = export_technical_svg(res, str(tmp_path / "orbit_teknik.svg"))
    text = open(out, encoding="utf-8").read()
    assert os.path.exists(out) and text.startswith("<svg")
    for token in ("TEKNİK ÇİZİM", "P (periapsis)", "A (apoapsis)", "Ölçek:", "2a =", "Test"):
        assert token in text
    # XML olarak ayrıştırılabilir
    import xml.etree.ElementTree as ET

    ET.fromstring(text)
    # DXF (R12 minimal)
    dxf_path = export_dxf(res, str(tmp_path / "orbit_teknik.dxf"))
    dtext = open(dxf_path, encoding="utf-8").read()
    assert dtext.startswith("0\nSECTION")
    for token in ("ENTITIES", "ORBIT", "PLANET", "CIRCLE", "LINE", "EOF"):
        assert token in dtext
    assert dtext.count("\nLINE\n") >= 10
