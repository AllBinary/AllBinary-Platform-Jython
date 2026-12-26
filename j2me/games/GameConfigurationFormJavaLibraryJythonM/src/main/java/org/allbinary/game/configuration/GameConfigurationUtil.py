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
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameConfigurationUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.GAUGE_UPDATE = "Gauge Update: "
        self.FROM = " from: "
        self.TO = " to: "
        self.COMPETITION_VALUE = 1

    def __init__(self):
        GameConfigurationUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameConfigurationUtil.instance
    

    # throws Exception
    @java_hints(gameOptionsForm="GameOptionsForm", gauge="GameConfigurationGauge")
    def change(self, gameOptionsForm, gauge):
        from ab.org.allbinary.game.configuration.GameConfigurationSingleton import GameConfigurationSingleton
        self.update(gauge)
        gameConfigurationSingleton = GameConfigurationSingleton.getInstance()
        gameConfiguration = gameConfigurationSingleton.getInstanceByName(gauge.getLabel())
        self.updateChallange(gameOptionsForm, gameConfiguration)
    

    # throws Exception
    @java_hints(gauge="GameConfigurationGauge")
    def update(self, gauge):
        from ab.org.allbinary.game.configuration.GameConfigurationSingleton import GameConfigurationSingleton
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        gameConfigurationSingleton = GameConfigurationSingleton.getInstance()
        gameConfiguration = gameConfigurationSingleton.getInstanceByName(gauge.getLabel())
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        value = smallIntegerSingletonFactory.getAt(gauge.getValue() + int(gameConfiguration.getMinValue()))
        stringBuffer = StringMaker()
        stringBuffer.append(self.GAUGE_UPDATE)
        stringBuffer.append(gameConfiguration.getName())
        stringBuffer.append(self.FROM)
        stringBuffer.appendint(int(gameConfiguration.getValue()))
        stringBuffer.append(self.TO)
        stringBuffer.appendint(int(value))
        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.UPDATE)
        gameConfiguration.setValue(value)
    

    # throws Exception
    @java_hints(gauge="GameConfigurationGauge")
    def setDefault(self, gauge):
        from ab.org.allbinary.game.configuration.GameConfigurationSingleton import GameConfigurationSingleton
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        gameConfigurationSingleton = GameConfigurationSingleton.getInstance()
        gameConfiguration = gameConfigurationSingleton.getInstanceByName(gauge.getLabel())
        stringBuffer = StringMaker()
        stringBuffer.append("Gauge Default: ")
        stringBuffer.append(gameConfiguration.getName())
        stringBuffer.append(self.TO)
        stringBuffer.appendint(int(gameConfiguration.getDefaultValue()))
        self.logUtil.putF(unicode(stringBuffer), self, "setDefault")
        gauge.setValue((_jw if [_jw for _jw in (int(gameConfiguration.getDefaultValue()) - int(gameConfiguration.getMinValue()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
        gameConfiguration.setValue(gameConfiguration.getDefaultValue())
    

    # throws Exception
    @java_hints(gameOptionsForm="GameOptionsForm", gameConfiguration="GameConfiguration")
    def updateChallange(self, gameOptionsForm, gameConfiguration):
        from ab.org.allbinary.game.configuration.GameConfigurationSingleton import GameConfigurationSingleton
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.org.allbinary.game.configuration.GameConfigurationGauge import GameConfigurationGauge
        from ab.javax.microedition.lcdui.Item import Item
        gameConfigurationSingleton = GameConfigurationSingleton.getInstance()
        gameConfigurationCentral = GameConfigurationCentral.getInstance()
        if gameConfiguration is gameConfigurationCentral.CHALLENGE_LEVEL:
            self.logUtil.putF(self.commonStrings.START, self, "updateChallange")
            gameConfigurationCentral.COLLIDE_DAMAGE.setValue(gameConfiguration.getValue())
            gameConfigurationCentral.ATTACK_CHALLENGE_LEVEL.setValue(gameConfiguration.getValue())
            gameConfigurationCentral.DURABILITY_CHALLENGE_LEVEL.setValue(gameConfiguration.getValue())
            gameConfigurationCentral.SPEED_CHALLENGE_LEVEL.setValue(gameConfiguration.getValue())
            size = gameOptionsForm.size()
            for index in range(0, size):
                item = gameOptionsForm.get(index)
                if isinstance(item, GameConfigurationGauge):
                    gauge = item
                    name = item.getLabel()
                    nextGameConfiguration = gameConfigurationSingleton.getInstanceByName(name)
                    if nextGameConfiguration is gameConfigurationCentral.COLLIDE_DAMAGE:
                        gauge.setValue((_jw if [_jw for _jw in (int(gameConfigurationCentral.COLLIDE_DAMAGE.getValue()) - int(gameConfiguration.getMinValue()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    elif nextGameConfiguration is gameConfigurationCentral.DURABILITY_CHALLENGE_LEVEL:
                        gauge.setValue((_jw if [_jw for _jw in (int(gameConfigurationCentral.DURABILITY_CHALLENGE_LEVEL.getValue()) - int(gameConfiguration.getMinValue()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    elif nextGameConfiguration is gameConfigurationCentral.ATTACK_CHALLENGE_LEVEL:
                        gauge.setValue((_jw if [_jw for _jw in (int(gameConfigurationCentral.ATTACK_CHALLENGE_LEVEL.getValue()) - int(gameConfiguration.getMinValue()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
                    elif nextGameConfiguration is gameConfigurationCentral.SPEED_CHALLENGE_LEVEL:
                        gauge.setValue((_jw if [_jw for _jw in (int(gameConfigurationCentral.SPEED_CHALLENGE_LEVEL.getValue()) - int(gameConfiguration.getMinValue()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000))
    

    def updateCompetitionValue(self):
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        self.logUtil.putF(self.commonStrings.START, self, "updateCompetitionValue")
        gameConfigurationCentral = GameConfigurationCentral.getInstance()
        self.COMPETITION_VALUE = (_jw if [_jw for _jw in (int(gameConfigurationCentral.COLLIDE_DAMAGE.getValue()) + int(gameConfigurationCentral.ATTACK_CHALLENGE_LEVEL.getValue()) + int(gameConfigurationCentral.DURABILITY_CHALLENGE_LEVEL.getValue()) + int(gameConfigurationCentral.SPEED_CHALLENGE_LEVEL.getValue()),)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000)
        self.COMPETITION_VALUE = (int(self.COMPETITION_VALUE) >> (int(2) & 31))
    

    def getCompetitionValue(self):
        return self.COMPETITION_VALUE
# from javax.microedition.lcdui.Item import Item
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonStrings import CommonStrings


def _GameConfigurationUtil_instance():
    return GameConfigurationUtil()

lazy_static(GameConfigurationUtil, "instance", _GameConfigurationUtil_instance)

