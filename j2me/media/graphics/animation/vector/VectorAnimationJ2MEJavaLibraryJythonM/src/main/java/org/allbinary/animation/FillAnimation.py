# -*- coding: utf-8 -*-
# Generated Code Do Not Modify
# package org.allbinary.animation

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation


@java_inherited_overloads
class FillAnimation(IndexedAnimation):
    def _java_defaults(self):
        vars(self).setdefault("pixelBuffer", None)
        vars(self).setdefault("width", 0)
        vars(self).setdefault("height", 0)

    def _init_fields(self):
        if "pixelBuffer" not in vars(self): self.pixelBuffer = None
        if "width" not in vars(self): self.width = 0
        if "height" not in vars(self): self.height = 0
    

    @java_hints(pixelBuffer="list[int]", width="int", height="int", animationBehavior="AnimationBehavior")
    def __init__(self, pixelBuffer, width, height, animationBehavior):
        FillAnimation._java_defaults(self)
        super(FillAnimation, self).__init__(animationBehavior)
        FillAnimation._init_fields(self)
        self.width = 100
        self.height = 100
        self.pixelBuffer = pixelBuffer
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getBasicColorP() is None or int(self.getBasicColorP()) != int(basicColor):
            changed = True
        java_super_call(super(FillAnimation, self), "setBasicColorP", basicColor)
        if changed:
            self.updateModifiers()
    

    @java_hints(basicColor="BasicColor")
    def changeBasicColor(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        changed = False
        if self.getChangeBasicColor() is None or int(self.getChangeBasicColor()) != int(basicColor):
            changed = True
        java_super_call(super(FillAnimation, self), "changeBasicColor", basicColor)
        if changed:
            self.updateModifiers()
    

    @java_hints(alpha="int")
    def setAlpha(self, alpha):
        changed = False
        if self.alphaP != alpha:
            changed = True
        java_super_call(super(FillAnimation, self), "setAlpha", alpha)
        if changed:
            self.updateModifiers()
    

    @java_hints(scaleX="float", scaleY="float")
    def setScale(self, scaleX, scaleY):
        pass
    

    @java_hints(maxScaleX="float", maxScaleY="float")
    def setMaxScale(self, maxScaleX, maxScaleY):
        pass
    

    def updateModifiers(self):
        pass
    

    @java_hints(g="Graphics")
    def paint(self, g):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        g.drawRGB(self.pixelBuffer, 0, self.width, 0, 0, self.width, self.height, True)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.graphics.color.BasicColor import BasicColor


