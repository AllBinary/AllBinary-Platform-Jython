# -*- coding: utf-8 -*-
#
# AllBinary Open License Version 1
# Copyright (c) 2011 AllBinary
# 
# By agreeing to this license you and any business entity you represent are
# legally bound to the AllBinary Open License Version 1 legal agreement.
# 
# You may obtain the AllBinary Open License Version 1 legal agreement from
# AllBinary or the root directory of AllBinary's AllBinary Platform repository.
# 
# Created By: Travis Berthelot
#  
# Generated Code Do Not Modify
# package org.allbinary.animation.image

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.ImageSegmentAnimation import ImageSegmentAnimation


@java_inherited_overloads
class RightToLeftImageAnimation(ImageSegmentAnimation):
    def _java_defaults(self):
        vars(self).setdefault("startWidth", 0)
        vars(self).setdefault("currentWidth", 0)
        vars(self).setdefault("anchor_pRightToLeftImageAnimation", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        if "startWidth" not in vars(self): self.startWidth = 0
        if "currentWidth" not in vars(self): self.currentWidth = 0
        self.anchor_pRightToLeftImageAnimation = Anchor.TOP_LEFT
    

    @java_hints(image="Image", animationBehavior="AnimationBehavior")
    def __init__(self, image, animationBehavior):
        RightToLeftImageAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        super(RightToLeftImageAnimation, self).__init__(image, PrimitiveIntUtil.getArrayInstance(), animationBehavior)
        RightToLeftImageAnimation._init_fields(self)
        self.setFrame(self.getSize() - 1)
    

    def nextFrame(self):
        java_super_call(super(RightToLeftImageAnimation, self), "previousFrame")
        self.update()
    

    def previousFrame(self):
        java_super_call(super(RightToLeftImageAnimation, self), "nextFrame")
        self.update()
    

    @java_hints(index="int")
    def setFrame(self, index):
        java_super_call(super(RightToLeftImageAnimation, self), "setFrame", index)
        self.update()
    

    def update(self):
        self.startWidth = java_divide(self.getDrawWidth() * self.getFrame(), self.getSize())
        self.currentWidth = self.getDrawWidth() - self.startWidth
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        graphics.drawRegion(self.getImage(), self.startWidth, self.getStartY(), self.currentWidth, self.getDrawHeight(), Sprite.TRANS_NONE, (_jw if [_jw for _jw in (x + self.startWidth,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), y, self.anchor_pRightToLeftImageAnimation)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


