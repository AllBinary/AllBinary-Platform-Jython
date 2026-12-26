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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.sprite.AllBinarySpriteRotationAnimation import AllBinarySpriteRotationAnimation


@java_inherited_overloads
class AllBinaryAdjustedSpriteRotationAnimation(AllBinarySpriteRotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)

    def _init_fields(self):
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
    

    @java_hints(sprite="Sprite", image="Image", dx="int", dy="int", animationBehavior="AnimationBehavior")
    def __init__(self, sprite, image, dx, dy, animationBehavior):
        AllBinaryAdjustedSpriteRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        super(AllBinaryAdjustedSpriteRotationAnimation, self).__init__(sprite, image, animationBehavior)
        AllBinaryAdjustedSpriteRotationAnimation._init_fields(self)
        self.dx = dx
        self.dy = dy
    

    @java_hints(g="Graphics", x="int", y="int")
    def paintXY(self, g, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.setPosition((_jw if [_jw for _jw in (x + self.dx,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + self.dy,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        self.paint(g)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior


