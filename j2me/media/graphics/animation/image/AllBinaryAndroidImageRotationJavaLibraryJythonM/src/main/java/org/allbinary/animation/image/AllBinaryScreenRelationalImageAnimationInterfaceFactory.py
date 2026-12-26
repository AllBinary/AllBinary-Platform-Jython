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
from ab.org.allbinary.animation.image.BaseImageAnimationFactory import BaseImageAnimationFactory


@java_inherited_overloads
class AllBinaryScreenRelationalImageAnimationInterfaceFactory(BaseImageAnimationFactory):
    def _java_defaults(self):
        vars(self).setdefault("lastImage", None)

    def _init_fields(self):
        from ab.javax.microedition.lcdui.NullImage import NullImage
        self.lastImage = NullImage.NULL_IMAGE
    

    @java_hints(image="Image", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, image, animationBehaviorFactory):
        AllBinaryScreenRelationalImageAnimationInterfaceFactory._java_defaults(self)
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.graphics.displayable.ScreenRelationalUtil import ScreenRelationalUtil
        from ab.org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
        from ab.org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
        from ab.org.microemu.android.device.AndroidImageInterface import AndroidImageInterface
        super(AllBinaryScreenRelationalImageAnimationInterfaceFactory, self).__init__(image, PrimitiveIntUtil.getArrayInstance(), 0, 0, 0, 0, animationBehaviorFactory)
        AllBinaryScreenRelationalImageAnimationInterfaceFactory._init_fields(self)
        if self.lastImage is not NullImage.NULL_IMAGE:
            androidImageInterface = self.lastImage
            androidImageInterface.getBitmap().recycle()
        scale = ScreenRelationalUtil.getInstance().getScaleImage(image)
        self.lastImage = ImageScaleUtil.getInstance().createImage(GameFeatureImageCacheFactory.getInstance(), self.getImage(), scale, scale, False)
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.ImageAnimation import ImageAnimation
        from ab.org.allbinary.animation.Animation import Animation
        return ImageAnimation(self.lastImage, self.animationBehaviorFactory.getOrCreateInstance())
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.image.GameFeatureImageCacheFactory import GameFeatureImageCacheFactory
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.graphics.displayable.ScreenRelationalUtil import ScreenRelationalUtil
# from org.allbinary.logic.math.PrimitiveIntUtil import PrimitiveIntUtil
# from org.allbinary.media.image.ImageScaleUtil import ImageScaleUtil
# from org.microemu.android.device.AndroidImageInterface import AndroidImageInterface


