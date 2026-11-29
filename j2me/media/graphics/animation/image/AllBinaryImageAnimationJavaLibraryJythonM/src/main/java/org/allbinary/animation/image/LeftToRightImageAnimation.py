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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.org.allbinary.animation.image.ImageSegmentAnimation import ImageSegmentAnimation


@java_inherited_overloads
class LeftToRightImageAnimation(ImageSegmentAnimation):
    def _java_defaults(self):
        vars(self).setdefault("currentWidth", 0)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        if "currentWidth" not in vars(self): self.currentWidth = 0
        self.anchor = Anchor.TOP_LEFT
    

    def __init__(self, image, sequenceArray, animationBehavior):
        LeftToRightImageAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(LeftToRightImageAnimation, self).__init__(image, sequenceArray, animationBehavior)
        LeftToRightImageAnimation._init_fields(self)
        self.currentWidth = 0
        if self.getSequence()[0] == -1:
            self.setFrame(self.getSize() - 1)
    

    def nextFrame(self):
        if self.getSequence()[0] == -1:
            java_super_call(super(LeftToRightImageAnimation, self), "previousFrame")
        else:
            java_super_call(super(LeftToRightImageAnimation, self), "nextFrame")
        self.update()
    

    def previousFrame(self):
        if self.getSequence()[0] == -1:
            java_super_call(super(LeftToRightImageAnimation, self), "nextFrame")
        else:
            java_super_call(super(LeftToRightImageAnimation, self), "previousFrame")
        self.update()
    

    def setFrame(self, index):
        java_super_call(super(LeftToRightImageAnimation, self), "setFrame", index)
        self.update()
    

    def update(self):
        self.currentWidth = java_divide(self.getDrawWidth() * self.getFrame(), self.getSize())
    

    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        graphics.drawRegion(self.getImage(), self.getStartX(), self.getStartY(), self.currentWidth, self.getDrawHeight(), Sprite.TRANS_NONE, x, y, self.anchor)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor


