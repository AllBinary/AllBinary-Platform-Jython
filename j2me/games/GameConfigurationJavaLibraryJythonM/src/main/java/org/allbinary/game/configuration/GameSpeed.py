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
# package org.allbinary.game.configuration

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameSpeed(object):
    instance = None
    

    def getSpeed(self):
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        speedGameConfiguration = GameConfigurationCentral.getInstance().SPEED
        return ((_jw if [_jw for _jw in (int(speedGameConfiguration.getMaxValue()) - int(speedGameConfiguration.getValue()) + 1,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    def getDelay(self):
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        speedGameConfiguration = GameConfigurationCentral.getInstance().SPEED
        return (_jw if [_jw for _jw in (19 * (int(speedGameConfiguration.getMaxValue()) - int(speedGameConfiguration.getValue())),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
    

    @staticmethod
    def getInstance():
        return GameSpeed.instance


def _GameSpeed_instance():
    return GameSpeed()

lazy_static(GameSpeed, "instance", _GameSpeed_instance)

