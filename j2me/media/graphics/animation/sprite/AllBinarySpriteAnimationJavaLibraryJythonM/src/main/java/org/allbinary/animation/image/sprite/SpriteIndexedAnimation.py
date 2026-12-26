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
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
from ab.org.allbinary.graphics.color.ColorCompositeInterface import ColorCompositeInterface


@java_inherited_overloads
class SpriteIndexedAnimation(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(IndexedAnimation, ColorCompositeInterface))
    def _java_defaults(self):
        vars(self).setdefault("sprite", None)
        vars(self).setdefault("image", None)
        vars(self).setdefault("basicColorArray", None)

    def _init_fields(self):
        if "sprite" not in vars(self): self.sprite = None
        if "image" not in vars(self): self.image = None
        if "basicColorArray" not in vars(self): self.basicColorArray = None
    

    @java_hints(sprite="Sprite", image="Image", basicColorArray="list[BasicColor]", animationBehavior="AnimationBehavior")
    def __init__(self, sprite, image, basicColorArray, animationBehavior):
        SpriteIndexedAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        super(SpriteIndexedAnimation, self).__init__(animationBehavior)
        SpriteIndexedAnimation._init_fields(self)
        self.sprite = sprite
        self.image = image
        self.basicColorArray = basicColorArray
        if len(self.basicColorArray) != 0 and self.getSize() != len(self.basicColorArray):
            raise Exception(unicode(StringMaker().append(CommonLabels.getInstance().TOTAL_LABEL).appendint(self.getSize()).append("!=").appendint(len(self.basicColorArray))))
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

    @java_hints(basicColor="BasicColor")
    def setBasicColorP(self, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        for index in range(0, len(self.basicColorArray)):
            if basicColor is self.basicColorArray[index]:
                self.setFrame(index)
                break
    

    def getBasicColorP(self):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        from ab.org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
        if len(self.basicColorArray) < self.getFrame():
            return self.basicColorArray[self.getFrame()]
        else:
            return BasicColorFactory.getInstance().WHITE
    

    @java_hints(graphics="Graphics", frame="int", x="int", y="int")
    def paintFrame(self, graphics, frame, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.setFrame(frame)
        self.sprite.setPosition(x, y)
        self.sprite.paint(graphics)
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.setPosition(x, y)
        self.sprite.paint(graphics)
    

    @java_hints(graphics="Graphics")
    def paint(self, graphics):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.sprite.paint(graphics)
    

    def nextFrame(self):
        self.sprite.nextFrame()
    

    def previousFrame(self):
        self.sprite.prevFrame()
    

    def getSize(self):
        return self.sprite.getRawFrameCount()
    

    @java_hints(frame="int")
    def setFrame(self, frame):
        self.sprite.setFrame(frame)
    

    def getFrame(self):
        return self.sprite.getFrame()
    

    def isLastFrame(self):
        if self.sprite.getFrame() == (_jw if [_jw for _jw in (self.getSize() - 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000):
            return True
        else:
            return False
    

    def getLastFrame(self):
        return self.getSize()
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    # throws Exception
    def close(self):
        pass
    

    # throws Throwable
    def finalize(self):
        pass
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.color.BasicColorFactory import BasicColorFactory
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels


