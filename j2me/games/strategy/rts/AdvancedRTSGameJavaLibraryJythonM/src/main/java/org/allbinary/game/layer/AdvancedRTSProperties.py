# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


class AdvancedRTSProperties(object):

    def _init_fields(self):
        if "shakeListener" not in vars(self): self.shakeListener = None
        if "vibration" not in vars(self): self.vibration = None
        if "duration" not in vars(self): self.duration = 0
        if "waypointBehaviorBase" not in vars(self): self.waypointBehaviorBase = None
    

    @staticmethod
    def createPropertiesSimulated():
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.animation.transition.shake.NoShakeAnimationListener import NoShakeAnimationListener
        from ab.org.allbinary.media.AllBinaryNoVibration import AllBinaryNoVibration
        return AdvancedRTSProperties(NoShakeAnimationListener.NO_SHAKE_ANIMATION_LISTENER, AllBinaryNoVibration.NO_VIBRATION, 0, WaypointBehaviorBase())
    

    @staticmethod
    def createProperties():
        from ab.org.allbinary.game.layer.WaypointBehaviorBase import WaypointBehaviorBase
        from ab.org.allbinary.animation.transition.shake.ShakeAnimationListenerFactory import ShakeAnimationListenerFactory
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.media.AllBinaryVibration import AllBinaryVibration
        return AdvancedRTSProperties(ShakeAnimationListenerFactory.getInstance(), AllBinaryVibration.getInstance(), (_jw if [_jw for _jw in (int(GameConfigurationCentral.getInstance().VIBRATION.getValue()) * 100,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), WaypointBehaviorBase())
    

    @java_hints(shakeListener="ShakeAnimationListener", vibration="AllBinaryVibrationME", duration="int", waypointBehaviorBase="TickableInterface")
    def __init__(self, shakeListener, vibration, duration, waypointBehaviorBase):
        from ab.org.allbinary.animation.transition.shake.ShakeAnimationListener import ShakeAnimationListener
        from ab.org.allbinary.game.tick.TickableInterface import TickableInterface
        from ab.org.allbinary.media.AllBinaryVibrationME import AllBinaryVibrationME
        AdvancedRTSProperties._init_fields(self)
        self.shakeListener = shakeListener
        self.vibration = vibration
        self.duration = duration
        self.waypointBehaviorBase = waypointBehaviorBase
# from org.allbinary.animation.transition.shake.NoShakeAnimationListener import NoShakeAnimationListener
# from org.allbinary.animation.transition.shake.ShakeAnimationListener import ShakeAnimationListener
# from org.allbinary.animation.transition.shake.ShakeAnimationListenerFactory import ShakeAnimationListenerFactory
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
# from org.allbinary.game.tick.TickableInterface import TickableInterface
# from org.allbinary.media.AllBinaryNoVibration import AllBinaryNoVibration
# from org.allbinary.media.AllBinaryVibration import AllBinaryVibration
# from org.allbinary.media.AllBinaryVibrationME import AllBinaryVibrationME


