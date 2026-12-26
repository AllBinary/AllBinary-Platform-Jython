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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.AnimationInterfaceFactoryInterface import AnimationInterfaceFactoryInterface


class ImageCaptionIndexedAnimationFactory(AnimationInterfaceFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.image.AnimationFactoryImageScaleUtil import AnimationFactoryImageScaleUtil
        from ab.org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        self.animationFactoryImageScaleUtil = AnimationFactoryImageScaleUtil.getInstance()
        self.animationFactorySpriteScaleUtil = AnimationFactorySpriteScaleUtil.getInstance()
        if "captionImage" not in vars(self): self.captionImage = None
        if "spriteMovieImage" not in vars(self): self.spriteMovieImage = None
        if "frameWidth" not in vars(self): self.frameWidth = 0
        if "frameHeight" not in vars(self): self.frameHeight = 0
        if "captionDx" not in vars(self): self.captionDx = 0
        if "captionDy" not in vars(self): self.captionDy = 0
        if "dx" not in vars(self): self.dx = 0
        if "dy" not in vars(self): self.dy = 0
        if "time" not in vars(self): self.time = 0
        if "soundInterface" not in vars(self): self.soundInterface = None
        self.scaleProperties = ScaleProperties.instance
        if "animationBehaviorFactory" not in vars(self): self.animationBehaviorFactory = None
    

    @java_hints(captionImage="Image", spriteMovieImage="Image", soundInterface="Sound", frameWidth="int", frameHeight="int", captionDx="int", captionDy="int", dx="int", dy="int", time="int", animationBehaviorFactory="AnimationBehaviorFactory")
    def __init__(self, captionImage, spriteMovieImage, soundInterface, frameWidth, frameHeight, captionDx, captionDy, dx, dy, time, animationBehaviorFactory):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.media.audio.Sound import Sound
        ImageCaptionIndexedAnimationFactory._init_fields(self)
        if animationBehaviorFactory is AnimationBehaviorFactory.getInstance():
            ForcedLogUtil.log("Using default AnimationBehaviorFactory with IndexedAnimationFactory", self)
        self.captionImage = captionImage
        self.spriteMovieImage = spriteMovieImage
        self.frameWidth = frameWidth
        self.frameHeight = frameHeight
        self.captionDx = captionDx
        self.captionDy = captionDy
        self.dx = dx
        self.dy = dy
        self.time = time
        self.soundInterface = soundInterface
        self.animationBehaviorFactory = animationBehaviorFactory
    

    # throws Exception
    @java_hints(instanceId="int")
    def getInstance(self, instanceId):
        from ab.org.allbinary.animation.image.sprite.SpriteIndexedAnimation import SpriteIndexedAnimation
        from ab.javax.microedition.lcdui.Image import Image
        from ab.javax.microedition.lcdui.game.Sprite import Sprite
        from ab.javax.microedition.media.Player import Player
        from ab.org.allbinary.animation.Animation import Animation
        from ab.org.allbinary.animation.IndexedAnimation import IndexedAnimation
        from ab.org.allbinary.animation.caption.CaptionIndexedAnimation import CaptionIndexedAnimation
        from ab.org.allbinary.animation.image.ImageAnimation import ImageAnimation
        from ab.org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
        scaledImage = self.animationFactoryImageScaleUtil.createImage(self.captionImage, self.captionImage.getWidth(), self.captionImage.getHeight(), self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        animationInterface = ImageAnimation(scaledImage, self.animationBehaviorFactory.getOrCreateInstance())
        sprite = self.animationFactorySpriteScaleUtil.createImage(self.spriteMovieImage, self.frameWidth, self.frameHeight, self.scaleProperties.scaleWidth, self.scaleProperties.scaleHeight)
        movieIndexedAnimationInterface = SpriteIndexedAnimation(sprite, self.spriteMovieImage, BasicColorUtil.getInstance().ZERO_ARRAY, self.animationBehaviorFactory.getOrCreateInstance())
        player = self.soundInterface.getPlayerP()
        if player is None:
            raise Exception("Sound Was not Initialized")
        return CaptionIndexedAnimation(animationInterface, movieIndexedAnimationInterface, player, self.captionDx, self.captionDy, self.dx, self.dy, self.time, self.animationBehaviorFactory.getOrCreateInstance())
    

    @java_hints(scaleProperties="ScaleProperties")
    def setInitialScale(self, scaleProperties):
        from ab.org.allbinary.media.ScaleProperties import ScaleProperties
        self.scaleProperties = scaleProperties
# from javax.microedition.lcdui.Image import Image
# from javax.microedition.lcdui.game.Sprite import Sprite
# from javax.microedition.media.Player import Player
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehaviorFactory import AnimationBehaviorFactory
# from org.allbinary.animation.IndexedAnimation import IndexedAnimation
# from org.allbinary.animation.caption.CaptionIndexedAnimation import CaptionIndexedAnimation
# from org.allbinary.animation.image.ImageAnimation import ImageAnimation
# from org.allbinary.graphics.color.BasicColorUtil import BasicColorUtil
# from org.allbinary.image.AnimationFactoryImageScaleUtil import AnimationFactoryImageScaleUtil
# from org.allbinary.image.sprite.AnimationFactorySpriteScaleUtil import AnimationFactorySpriteScaleUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.media.ScaleProperties import ScaleProperties
# from org.allbinary.media.audio.Sound import Sound


