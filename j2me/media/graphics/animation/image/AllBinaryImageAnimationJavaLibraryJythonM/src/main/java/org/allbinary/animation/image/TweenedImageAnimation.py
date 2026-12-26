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

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation


@java_inherited_overloads
class TweenedImageAnimation(IndexedAnimation):
    def _java_defaults(self):
        vars(self).setdefault("image", None)
        vars(self).setdefault("dx", 0)
        vars(self).setdefault("dy", 0)
        vars(self).setdefault("totalFrames", 0)
        vars(self).setdefault("circularIndexUtil", None)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        if "image" not in vars(self): self.image = None
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
        if "totalFrames" not in vars(self): self.totalFrames = 0
        if "circularIndexUtil" not in vars(self): self.circularIndexUtil = None
        self.anchor = Anchor.TOP_LEFT
    

    @java_hints(image="Image", dx="int", dy="int", totalFrames="int", animationBehavior="AnimationBehavior")
    def __init__(self, image, dx, dy, totalFrames, animationBehavior):
        TweenedImageAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(TweenedImageAnimation, self).__init__(animationBehavior)
        TweenedImageAnimation._init_fields(self)
        self.image = image
        self.dx = dx
        self.dy = dy
        self.totalFrames = totalFrames
        self.circularIndexUtil = CircularIndexUtil.createInstance(self.totalFrames)
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

    def nextFrame(self):
        self.circularIndexUtil.next()
    

    def previousFrame(self):
        self.circularIndexUtil.previous()
    

    @java_hints(index="int")
    def setFrame(self, index):
        self.circularIndexUtil.setIndex(index)
    

    def getFrame(self):
        return self.circularIndexUtil.getIndex()
    

    def getSize(self):
        return self.totalFrames
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        frame = self.getFrame()
        currentX = (_jw if [_jw for _jw in (self.dx * frame,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        currentY = (_jw if [_jw for _jw in (self.dy * frame,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        graphics.drawImage(self.image, (_jw if [_jw for _jw in (x + currentX,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (y + currentY,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), self.anchor)
    

    # throws Exception
    def close(self):
        from ab.org.allbinary.DisposalUtil import DisposalUtil
        DisposalUtil.getInstance().disposeImage(self.image)
    

    # throws Throwable
    def finalize(self):
        from ab.org.allbinary.DisposalUtil import DisposalUtil
        DisposalUtil.getInstance().disposeImage(self.image)
# from javax.microedition.lcdui.Graphics import Graphics
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.DisposalUtil import DisposalUtil
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.graphics.Anchor import Anchor
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


