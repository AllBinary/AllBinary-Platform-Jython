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
# package org.allbinary.animation.image.sprite

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.animation.image.sprite.SpriteIndexedAnimation import SpriteIndexedAnimation


@java_inherited_overloads
class AdjustedSpriteIndexedAnimation(SpriteIndexedAnimation):
    def _java_defaults(self):
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)

    def _init_fields(self):
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
    

    def __init__(self, sprite, image, basicColorArray, dx, dy, animationBehavior):
        AdjustedSpriteIndexedAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(AdjustedSpriteIndexedAnimation, self).__init__(sprite, image, basicColorArray, animationBehavior)
        AdjustedSpriteIndexedAnimation._init_fields(self)
        self.dx = dx
        self.dy = dy
    

    def paintFrame(self, graphics, frame, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.setFrame(frame)
        self.sprite.setPosition(x + self.dx, y + self.dy)
        java_super_call(super(AdjustedSpriteIndexedAnimation, self), "paint", graphics)
    

    def paintXY(self, g, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.setPosition(x + self.dx, y + self.dy)
        java_super_call(super(AdjustedSpriteIndexedAnimation, self), "paint", g)
    

    def paint(self, g):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.setPosition(self.dx, self.dy)
        java_super_call(super(AdjustedSpriteIndexedAnimation, self), "paint", g)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil


