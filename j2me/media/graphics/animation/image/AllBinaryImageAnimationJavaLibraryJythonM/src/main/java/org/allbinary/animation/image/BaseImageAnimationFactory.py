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
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class BaseImageAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.image.AnimationFactoryImageScaleUtil import AnimationFactoryImageScaleUtil
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        self.animationFactoryImageScaleUtil = AnimationFactoryImageScaleUtil.getInstance()
        if "image" not in vars(self): self.image = None
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
        if "sequenceArray" not in vars(self): self.sequenceArray = None
        if "animationFactoryInitializationVisitor" not in vars(self): self.animationFactoryInitializationVisitor = None
        self.scaleProperties = ScaleProperties.instance
    

    # throws Exception
    @staticmethod
    @java_hints(image="Image", sequenceArray="list[int]", width="int", height="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def createFactoryBase(image, sequenceArray, width, height, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        return BaseImageAnimationFactory(image, sequenceArray, width, height, 0, 0, animationBehaviorFactory)
    

    @java_hints(image="Image", sequenceArray="list[int]", width="int", height="int", dx="int", dy="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, image, sequenceArray, width, height, dx, dy, animationBehaviorFactory):
        from ab.org.allbinary.animation.image.AnimationFactoryInitializationVisitor import AnimationFactoryInitializationVisitor
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        BaseImageAnimationFactory._init_fields(self)
        self.animationFactoryInitializationVisitor = AnimationFactoryInitializationVisitor()
        self.image = image
        self.animationFactoryInitializationVisitor.width = width
        self.animationFactoryInitializationVisitor.height = height
        self.animationBehaviorFactory = animationBehaviorFactory
        self.sequenceArray = sequenceArray
        self.animationFactoryInitializationVisitor.dx = dx
        self.animationFactoryInitializationVisitor.dy = dy
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        return NullAnimationFactory.getFactoryInstance().getInstance(instanceId)
    

    def getImage(self):
        from ab.javax.microedition.lcdui.Image import Image
        return self.image
    

    def getSequenceArray(self):
        return self.sequenceArray
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        self.scaleProperties = scaleProperties
        if self.scaleProperties.shouldScale:
            self.scaleProperties.scaleWidth = java_d2i((float(self.animationFactoryInitializationVisitor.width) * self.scaleProperties.scaleX))
            self.scaleProperties.scaleHeight = java_d2i((float(self.animationFactoryInitializationVisitor.height) * self.scaleProperties.scaleY))
        else:
            pass
    

    def getAnimationFactoryInitializationVisitorP(self):
        return self.animationFactoryInitializationVisitor
    

    def getScalePropertiesP(self):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        return self.scaleProperties
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        commonSeps = CommonSeps.getInstance()
        commonLabels = CommonLabels.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(java_super_call(super(BaseImageAnimationFactory, self), "toString"))
        stringBuffer.append(commonLabels.HEIGHT_LABEL)
        stringBuffer.appendint(int(self.image.getHeight()))
        stringBuffer.append(commonSeps.SPACE)
        stringBuffer.append(unicode(self.animationFactoryInitializationVisitor))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.image.AnimationFactoryImageScaleUtil import AnimationFactoryImageScaleUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.media.ScaleProperties import ScaleProperties
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps


