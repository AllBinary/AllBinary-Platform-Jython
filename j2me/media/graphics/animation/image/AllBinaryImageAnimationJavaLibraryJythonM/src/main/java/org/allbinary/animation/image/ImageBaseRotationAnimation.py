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
from ab.java.lang.JavaRuntimeStatic import java_divide
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.RotationAnimation import RotationAnimation


@java_inherited_overloads
class ImageBaseRotationAnimation(RotationAnimation):
    def _java_defaults(self):
        vars(self).setdefault("image", None)
        vars(self).setdefault("anchor", 0)

    def _init_fields(self):
        from ab.org.allbinary.graphics.Anchor import Anchor
        if "image" not in vars(self): self.image = None
        self.anchor = Anchor.TOP_LEFT
    

    @java_hints(image="Image", angleInfo="AngleInfo", totalAngle="int", animationBehavior="AnimationBehavior")
    def __init__(self, image, angleInfo, totalAngle, animationBehavior):
        ImageBaseRotationAnimation._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.math.AngleInfo import AngleInfo
        from ab.org.allbinary.util.CircularIndexUtil import CircularIndexUtil
        super(ImageBaseRotationAnimation, self).__init__(angleInfo, CircularIndexUtil.createInstance(java_divide(totalAngle, angleInfo.getAngleIncrementInfo().getAngleIncrement())), animationBehavior)
        ImageBaseRotationAnimation._init_fields(self)
        self.image = image
    

    # throws Exception
    def getAnimationSize(self):
        return self.getSize()
    

    @java_hints(sequence="list[int]")
    def setSequence(self, sequence):
        pass
    

    def getSequence(self):
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        return PrimitiveIntUtil.getArrayInstance()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        graphics.drawImage(self.image, x, y, self.anchor)
    

    def getImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.image
    

    def getWidth(self):
        return self.image.getWidth()
    

    def getHeight(self):
        return self.image.getHeight()
    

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
# from org.allbinary.math.AngleInfo import AngleInfo
# from org.allbinary.util.CircularIndexUtil import CircularIndexUtil


