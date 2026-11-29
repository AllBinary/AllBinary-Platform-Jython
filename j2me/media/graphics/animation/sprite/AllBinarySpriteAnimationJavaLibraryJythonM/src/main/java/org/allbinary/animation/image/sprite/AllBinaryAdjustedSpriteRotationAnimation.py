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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.org.allbinary.animation.image.sprite.AllBinarySpriteRotationAnimation import AllBinarySpriteRotationAnimation


@java_inherited_overloads
class AllBinaryAdjustedSpriteRotationAnimation(AllBinarySpriteRotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)

    def _init_fields(self):
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
    

    def __init__(self, sprite, image, dx, dy, animationBehavior):
        AllBinaryAdjustedSpriteRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(AllBinaryAdjustedSpriteRotationAnimation, self).__init__(sprite, image, animationBehavior)
        AllBinaryAdjustedSpriteRotationAnimation._init_fields(self)
        self.dx = dx
        self.dy = dy
    

    def paintXY(self, g, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.setPosition(x + self.dx, y + self.dy)
        self.paint(g)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior


