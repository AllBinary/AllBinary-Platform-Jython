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
# package org.allbinary.media

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.media.AllBinaryVibrationME import AllBinaryVibrationME


@java_inherited_overloads
class AllBinaryVibration(AllBinaryVibrationME):
    VIBRATION = None
    def _java_defaults(self):
        vars(self).setdefault("vibrator", None)

    def _init_fields(self):
        from ab.android.content.Context import Context
        from ab.android.os.Vibrator import Vibrator
        from ab.org.allbinary.data.resource.ResourceUtil import ResourceUtil
        self.vibrator = ResourceUtil.getInstance().getContext().getSystemService(Context.VIBRATOR_SERVICE)
    

    def __init__(self):
        AllBinaryVibration._java_defaults(self)
        super(AllBinaryVibration, self).__init__()
        AllBinaryVibration._init_fields(self)
    

    @staticmethod
    def getInstance():
        return AllBinaryVibration.VIBRATION
    

    @staticmethod
    def init():
        from ab.org.allbinary.media.AllBinaryNoVibration import AllBinaryNoVibration
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        if int(GameConfigurationCentral.getInstance().VIBRATION.getValue()) == 0:
            AllBinaryVibration.VIBRATION = AllBinaryNoVibration.NO_VIBRATION
        else:
            AllBinaryVibration.VIBRATION = AllBinaryVibration()
    

    @java_hints(duration="int", type_="int", volume="int")
    def vibrate(self, duration, type_, volume):
        self.vibrator.vibrate(duration)
# from android.content.Context import Context
# from android.os.Vibrator import Vibrator
# from org.allbinary.data.resource.ResourceUtil import ResourceUtil
# from org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral


def _AllBinaryVibration_VIBRATION():
    from ab.org.allbinary.media.AllBinaryNoVibration import AllBinaryNoVibration
    return AllBinaryNoVibration.NO_VIBRATION

lazy_static(AllBinaryVibration, "VIBRATION", _AllBinaryVibration_VIBRATION)

