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
class TopToBottomImageAnimation(ImageSegmentAnimation):
    def _java_defaults(self):
        vars(self).setdefault("currentHeight", 0)
        vars(self).setdefault("anchor_pTopToBottomImageAnimation", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        if "currentHeight" not in vars(self): self.currentHeight = 0
        self.anchor_pTopToBottomImageAnimation = Anchor.TOP_LEFT
    

    @java_hints(image="Image", sequenceArray="list[int]", animationBehavior="AnimationBehavior")
    def __init__(self, image, sequenceArray, animationBehavior):
        TopToBottomImageAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(TopToBottomImageAnimation, self).__init__(image, sequenceArray, animationBehavior)
        TopToBottomImageAnimation._init_fields(self)
        self.currentHeight = 0
        if self.getSequence()[0] == -1:
            self.setFrame(self.getSize() - 1)
    

    def nextFrame(self):
        if self.getSequence()[0] == -1:
            java_super_call(super(TopToBottomImageAnimation, self), "previousFrame")
        else:
            java_super_call(super(TopToBottomImageAnimation, self), "nextFrame")
        self.update()
    

    def previousFrame(self):
        if self.getSequence()[0] == -1:
            java_super_call(super(TopToBottomImageAnimation, self), "nextFrame")
        else:
            java_super_call(super(TopToBottomImageAnimation, self), "previousFrame")
        self.update()
    

    @java_hints(index="int")
    def setFrame(self, index):
        java_super_call(super(TopToBottomImageAnimation, self), "setFrame", index)
        self.update()
    

    def update(self):
        self.currentHeight = java_divide(self.getDrawHeight() * self.getFrame(), self.getSize())
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        graphics.drawRegion(self.getImage(), self.getStartX(), self.getStartY(), self.getDrawWidth(), self.currentHeight, Sprite.TRANS_NONE, x, y, self.anchor_pTopToBottomImageAnimation)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor


