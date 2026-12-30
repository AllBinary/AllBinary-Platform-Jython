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
class BottomToTopImageAnimation(ImageSegmentAnimation):
    def _java_defaults(self):
        vars(self).setdefault("startHeight", 0)
        vars(self).setdefault("currentHeight", 0)
        vars(self).setdefault("anchor_pBottomToTopImageAnimation", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        if "startHeight" not in vars(self): self.startHeight = 0
        if "currentHeight" not in vars(self): self.currentHeight = 0
        self.anchor_pBottomToTopImageAnimation = Anchor.TOP_LEFT
    

    @java_hints(image="Image", animationBehavior="AnimationBehavior")
    def __init__(self, image, animationBehavior):
        BottomToTopImageAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        super(BottomToTopImageAnimation, self).__init__(image, PrimitiveIntUtil.getArrayInstance(), animationBehavior)
        BottomToTopImageAnimation._init_fields(self)
        self.setFrame(self.getSize() - 1)
    

    def nextFrame(self):
        java_super_call(super(BottomToTopImageAnimation, self), "previousFrame")
        self.update()
    

    def previousFrame(self):
        java_super_call(super(BottomToTopImageAnimation, self), "nextFrame")
        self.update()
    

    @java_hints(index="int")
    def setFrame(self, index):
        java_super_call(super(BottomToTopImageAnimation, self), "setFrame", index)
        self.update()
    

    def update(self):
        self.startHeight = java_divide(self.getDrawHeight() * self.getFrame(), self.getSize())
        self.currentHeight = self.getDrawHeight() - self.startHeight
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        graphics.drawRegion(self.getImage(), self.getStartX(), self.startHeight, self.getDrawWidth(), self.currentHeight, Sprite.TRANS_NONE, x, (_jw if [_jw for _jw in (y + self.startHeight,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor_pBottomToTopImageAnimation)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil


