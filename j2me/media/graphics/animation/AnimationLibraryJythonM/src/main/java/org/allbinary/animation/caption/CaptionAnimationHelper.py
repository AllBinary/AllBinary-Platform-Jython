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
# package org.allbinary.animation.caption

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.animation.caption.CaptionAnimationHelperBase import CaptionAnimationHelperBase


@java_inherited_overloads
class CaptionAnimationHelper(CaptionAnimationHelperBase):
    def _java_defaults(self):
        vars(self).setdefault("timeHelper", None)
        vars(self).setdefault("textAnimation", None)
        vars(self).setdefault("captionAnimation", None)
        vars(self).setdefault("animation", None)

    def _init_fields(self):
        from ab.org.allbinary.animation.AnimationBehavior import AnimationBehavior
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.animation.text.TextAnimation import TextAnimation
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.time.TimeDelayHelper import TimeDelayHelper
        self.timeHelper = TimeDelayHelper(620)
        self.textAnimation = TextAnimation(StringUtil.getInstance().EMPTY_STRING, AnimationBehavior.getInstance())
        if "captionAnimation" not in vars(self): self.captionAnimation = None
        self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    @java_hints(captionAnimation="Animation", captionDx="int", captionDy="int", dx="int", dy="int")
    def __init__(self, captionAnimation, captionDx, captionDy, dx, dy):
        CaptionAnimationHelper._java_defaults(self)
        from ab.org.allbinary.animation.caption.CaptionAnimation import CaptionAnimation
        from ab.org.allbinary.animation.Animation import Animation
        super(CaptionAnimationHelper, self).__init__()
        CaptionAnimationHelper._init_fields(self)
        self.captionAnimation = CaptionAnimation(captionAnimation, self.textAnimation, captionDx, captionDy, dx, dy)
    

    def isShowing(self):
        if self.animation is self.captionAnimation:
            return True
        else:
            return False
    

    def tick(self):
        from ab.org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
        from ab.org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
        if self.timeHelper.isTime(GameTickTimeDelayHelperFactory.getInstance().startTime):
            self.animation = NullAnimationFactory.getFactoryInstance().getInstance(0)
    

    @java_hints(message="str", basicColor="BasicColor")
    def update(self, message, basicColor):
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        self.textAnimation.setBasicColorP(basicColor)
        self.textAnimation.setText(message)
        self.animation = self.captionAnimation
        self.timeHelper.setStartTimeTNT()
    

    @java_hints(graphics="Graphics", x="int", y="int")
    def paintXY(self, graphics, x, y):
        from ab.javax.microedition.lcdui.Graphics import Graphics
        self.animation.paintXY(graphics, x, y)
# from javax.microedition.lcdui.Graphics import Graphics
# from org.allbinary.animation.Animation import Animation
# from org.allbinary.animation.AnimationBehavior import AnimationBehavior
# from org.allbinary.animation.NullAnimationFactory import NullAnimationFactory
# from org.allbinary.animation.text.TextAnimation import TextAnimation
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.time.GameTickTimeDelayHelperFactory import GameTickTimeDelayHelperFactory
# from org.allbinary.time.TimeDelayHelper import TimeDelayHelper


