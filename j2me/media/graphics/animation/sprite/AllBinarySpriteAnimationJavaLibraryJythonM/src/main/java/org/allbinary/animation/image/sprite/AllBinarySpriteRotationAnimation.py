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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.image.sprite.HackRotationSpriteIndexedAnimation import HackRotationSpriteIndexedAnimation


@java_inherited_overloads
class AllBinarySpriteRotationAnimation(HackRotationSpriteIndexedAnimation):
    

    @java_hints(sprite="Sprite", image="Image", animationBehavior="AnimationBehavior")
    def __init__(self, sprite, image, animationBehavior):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleFactory import AngleFactory
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        super(AllBinarySpriteRotationAnimation, self).__init__(sprite, image, AngleInfo.getInstance(((int((java_divide(AngleFactory.getInstance().TOTAL_ANGLE, sprite.getRawFrameCount()))) + 32768) % 65536 - 32768)), animationBehavior)
        self.angleInfo.adjustAngle(self.sprite.getFrame())
    

    def nextRotation(self):
        self.sprite.nextFrame()
        self.angleInfo.adjustAngle(self.sprite.getFrame())
    

    def previousRotation(self):
        self.sprite.prevFrame()
        self.angleInfo.adjustAngle(self.sprite.getFrame())
    

    @java_hints(direction="Direction")
    def setFrameByDirection(self, direction):
        from ab.org.allbinary.direction.Direction import Direction
        from ab.org.allbinary.math.Angle import Angle
        angle = self.directionUtil.getFrameAngle(direction)
        self.adjustFrameToAngle(angle)
    

    @java_hints(angle="Angle")
    def setFrameToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrameToAngle(angle)
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.sprite.setFrame(index)
        self.angleInfo.adjustAngle(self.getFrame())
    

    @java_hints(angle="Angle")
    def adjustFrameToAngle(self, angle):
        from ab.org.allbinary.math.Angle import Angle
        self.adjustFrame(angle.getValue())
    

    @java_hints(angle="int")
    def adjustFrame(self, angle):
        self.setFrame(self.frameUtil.getFrameForAngle(angle, int(self.angleInfo.getAngleIncrementInfo().getAngleIncrement())))
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.direction.Direction import Direction
# from org.allbinary.math.Angle import Angle
# from org.allbinary.math.AngleFactory import AngleFactory
# from org.allbinary.math.AngleInfo import AngleInfo


