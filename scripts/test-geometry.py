#!/usr/bin/env python3
import math,unittest
from svg_geometry import *
class GeometryTests(unittest.TestCase):
    def near(self,a,b):
        for x,y in zip(a,b):self.assertAlmostEqual(x,y,places=7)
    def test_cubic_endpoints(self):
        c=((0,0),(10,20),(20,10),(30,0));self.near(cubic(c,0),c[0]);self.near(cubic(c,1),c[-1])
    def test_split_exact(self):
        c=((0,0),(10,30),(20,-10),(40,20));a,b=split_cubic(c,.37)
        for i in range(11):
            t=i/10;self.near(cubic(a,t),cubic(c,t*.37));self.near(cubic(b,t),cubic(c,.37+.63*t))
    def test_quadratic(self):
        a,b,c=(0,0),(8,10),(12,1);z=quadratic_to_cubic(a,b,c)
        for t in (.1,.5,.9):self.near(cubic(z,t),lerp(lerp(a,b,t),lerp(b,c,t),t))
    def test_derivative(self):
        c=((0,0),(10,20),(20,10),(30,0));self.near(cubic_derivative(c,0),(30,60));self.near(cubic_derivative(c,1),(30,-30))
    def test_bounds(self):
        self.near(cubic_bounds(((0,0),(0,100),(100,100),(100,0))),(0,0,100,75))
    def test_join(self):
        l=tangent_cubic((0,0),(10,10),(0,1),(1,0),2,3);r=tangent_cubic((10,10),(20,0),(1,0),(0,-1),5,2);self.assertAlmostEqual(join_metrics(l,r)["angle_deg"],0);self.assertAlmostEqual(join_metrics(l,r)["c1_delta"],6)
    def test_transform_order(self):
        self.near(apply(compose(translate(10,20),scale(2)),(3,4)),(16,28))
    def test_inverse(self):
        m=compose(translate(5,4),rotation(37),scale(2,3));self.near(apply(inverse(m),apply(m,(12,-3))),(12,-3))
    def test_singular(self):
        with self.assertRaises(ValueError):inverse(scale(0))
    def test_pivot(self):self.near(apply(rotation(90,(5,5)),(8,5)),(5,8))
    def test_meet(self):self.near(map_point((0,0),(0,0,100,50),(0,0,200,200)),(0,50))
    def test_slice(self):self.near(map_point((100,50),(0,0,100,50),(0,0,200,200),"slice"),(300,200))
    def test_crop(self):self.near(map_point((20,30),(10,20,50,50),(100,200,100,100)),(120,220))
    def test_full_circle(self):
        p=arc_commands((0,0),(10,10),0,360);self.assertEqual(len(p),3);self.near(p[0][1:],p[-1][-2:]);self.assertEqual(p[1][5],1)
    def test_negative_arc(self):
        p=arc_commands((0,0),(10,5),0,-90);self.assertEqual(p[1][5],0);self.near(p[-1][-2:],(0,-5))
    def test_circle_kappa(self):
        c=ellipse_cubics((0,0),(1,1))[0];self.near(c[1],(1,4/3*math.tan(math.pi/8)));self.near(c[-1],(0,1))
    def test_ellipse_rotation(self):self.near(ellipse_point((4,5),(10,3),0,90),(4,15))
    def test_smooth_corners(self):
        p=smooth_points([(0,0),(10,0),(10,10)],corners=[1]);self.near(p[1][-2:],(10,0));self.assertAlmostEqual(p[1][4],0);self.assertAlmostEqual(p[2][1],10)
    def test_fit_line(self):
        r=fit_cubic([(0,0),(2,0),(5,0),(8,0),(10,0)],(1,0),(1,0));self.assertLess(r["max_residual"],1e-6)
    def test_crossing(self):self.assertTrue(polyline_crossings([(0,0),(10,10),(0,10),(10,0)],False))
    def test_ribbon(self):
        q=sampled_ribbon(((0,0),(20,0),(40,0),(60,0)),[0,6,8,0],16);self.assertEqual(q["commands"][-1],["Z"]);self.assertFalse(q["warnings"])
    def test_ribbon_degenerate(self):
        with self.assertRaises(ValueError):sampled_ribbon(((0,0),(0,0),(10,0),(20,0)),[3,3])
    def test_iso(self):
        self.near(iso_project((1,1,1)),(0,0));self.near(iso_project((1,0,0)),(math.sqrt(3)/2,.5))
    def test_projection(self):self.near(perspective_project((2,3,10),focal=5),(1,-1.5))
    def test_contrast(self):self.assertAlmostEqual(contrast_ratio("#fff","#000"),21)
    def test_zero_precision(self):
        self.assertEqual(fmt(120,0),"120");self.assertEqual(fmt(-.01,0),"0")
    def test_invalid_precision(self):
        with self.assertRaises(ValueError):fmt(1,13)
    def test_signed_curvature_join(self):
        a=((-3,1),(-2,1),(-1,0),(0,0))
        b=((0,0),(1,0),(2,-1),(3,-1))
        self.assertAlmostEqual(join_metrics(a,b)["angle_deg"],0)
        self.assertGreater(join_metrics(a,b)["curvature_delta"],0)
        self.assertAlmostEqual(curvature(a,1),curvature(b,0))
    def test_fit_closed_run(self):
        with self.assertRaises(ValueError):fit_cubic([(0,0),(1,1),(0,0)],(1,0),(-1,0))
    def test_bad_color(self):
        with self.assertRaises(ValueError):contrast_ratio("#xyz","#fff")
if __name__=="__main__":unittest.main()
