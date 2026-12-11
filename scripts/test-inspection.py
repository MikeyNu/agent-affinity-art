#!/usr/bin/env python3
"""Coordinate and evidence-preservation regressions. Real renderer smoke is separate."""
import importlib.util
import tempfile
import unittest
from pathlib import Path
from svg_render import pixel_size, png_size, Renderer

spec=importlib.util.spec_from_file_location("inspect_svg",Path(__file__).with_name("inspect-svg.py"))
i=importlib.util.module_from_spec(spec);spec.loader.exec_module(i)

class InspectionTests(unittest.TestCase):
    def test_nonzero_origin_crop(self):
        self.assertEqual(i.crop_pixels([15,30,10,20],[10,20,40,80],160,320),(20,40,60,120))
    def test_fractional_crop_keeps_entire_region(self):
        self.assertEqual(i.crop_pixels([1.1,2.1,3.2,4.2],[0,0,10,10],20,20),(2,4,9,13))
    def test_outside_region_rejected(self):
        with self.assertRaisesRegex(ValueError,"outside"):
            i.region_box(["hand",-1,0,8,8],[0,0,24,24])
    def test_nan_region_rejected(self):
        with self.assertRaises(ValueError):i.region_box(["hand",0,0,float("nan"),8],[0,0,24,24])
    def test_path_as_label_rejected(self):
        with self.assertRaises(ValueError):i.region_box(["../hand",0,0,8,8],[0,0,24,24])
    def test_mismatched_viewbox_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp);a=p/"a.svg";b=p/"b.svg"
            a.write_text('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24"><circle cx="12" cy="12" r="4"/></svg>')
            b.write_text(a.read_text().replace("0 0 24 24","0 0 48 48"))
            with self.assertRaisesRegex(ValueError,"identical viewBoxes"):i.inspect(a,p/"out",compare=b)
            self.assertFalse((p/"out").exists())
    def test_letterboxed_viewport_rejected_before_output(self):
        with tempfile.TemporaryDirectory() as temp:
            p=Path(temp);source=p/"wide-art-square-page.svg"
            source.write_text('<svg xmlns="http://www.w3.org/2000/svg" width="200" height="200" viewBox="10 20 200 100"><rect x="40" y="35" width="20" height="20"/></svg>')
            original=source.read_bytes()
            with self.assertRaisesRegex(ValueError,"different aspect ratios"):i.inspect(source,p/"out",regions=[["contact",40,35,20,20]])
            self.assertFalse((p/"out").exists())
            self.assertEqual(source.read_bytes(),original)
    def test_matching_physical_units_keep_coordinate_mapping(self):
        i.check_viewport(b'<svg width="2in" height="72pt" viewBox="10 20 200 100"/>',[10,20,200,100])
    def test_viewbox_only_has_intrinsic_ratio(self):
        i.check_viewport(b'<svg viewBox="10 20 200 100"/>',[10,20,200,100])
    def test_relative_viewport_requires_resolution(self):
        with self.assertRaisesRegex(ValueError,"relative or incomplete"):
            i.check_viewport(b'<svg width="100%" height="100%" viewBox="0 0 200 100"/>',[0,0,200,100])
    def test_incomplete_viewport_requires_resolution(self):
        with self.assertRaisesRegex(ValueError,"relative or incomplete"):
            i.check_viewport(b'<svg width="200" viewBox="0 0 200 100"/>',[0,0,200,100])
    def test_css_viewport_override_cannot_bypass_guard(self):
        for source in [b'<svg width="200" height="100" style="height:200px"/>',b'<svg width="200" height="100"><style>svg {height:200px}</style></svg>']:
            with self.subTest(source=source):
                with self.assertRaisesRegex(ValueError,"CSS viewport sizing"):
                    i.check_viewport(source,[0,0,200,100])
    def test_preserve_existing_proof(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaisesRegex(ValueError,"previous evidence"):i.inspect("missing.svg",temp)
    def test_png_content_type_verified(self):
        with self.assertRaises(ValueError):png_size(b"a successful process is not a PNG")
    def test_large_zoom_bounded(self):
        with self.assertRaises(ValueError):pixel_size(8192,8192)
        with self.assertRaises(ValueError):pixel_size(True,64)
    def test_renderer_must_be_opened(self):
        with self.assertRaisesRegex(ValueError,"context"):Renderer().render(b"unused",24,24)

if __name__=="__main__":unittest.main()
