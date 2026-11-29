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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameConfiguration(object):
    MIN_VALUE = None

    def _init_fields(self):
        from ab.org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.name = StringUtil.getInstance().EMPTY_STRING
        self.defaultValue = SmallIntegerSingletonFactory.getInstance().getAt(0)
        self.value = GameConfiguration.MIN_VALUE
        self.minValue = self.defaultValue
        self.maxValue = self.defaultValue
        self.modifiable = BooleanFactory.getInstance().TRUE
    

    def __init__(self, name, defaultValue, minValue, maxValue):
        from ab.org.allbinary.game.configuration.GameConfigurationSingleton import GameConfigurationSingleton
        GameConfiguration._init_fields(self)
        self.setName(name)
        self.setDefaultValue(defaultValue)
        self.value = self.getDefaultValue()
        self.setMinValue(minValue)
        self.setMaxValue(maxValue)
        GameConfigurationSingleton.getInstance().getHashtable().put(self.getName(), self)
    

    # throws Exception
    def setValue(self, value):
        from ab.org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
        from ab.org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if self.value != value:
            oldValue = self.value
            self.value = value
            GameFeatureEventHandler.getInstance().fireEvent(GameFeatureEvent(self, unicode(StringMaker().append(self.name).append(" value: from: ").appendint(int(int(oldValue))).append(" to ").appendint(int(int(self.value))))))
    

    def getValue(self):
        return self.value
    

    def setMaxValue(self, maxValue):
        self.maxValue = maxValue
    

    def getMaxValue(self):
        return self.maxValue
    

    def setMinValue(self, minValue):
        self.minValue = minValue
    

    def getMinValue(self):
        return self.minValue
    

    def setName(self, name):
        self.name = name
    

    def getName(self):
        return self.name
    

    def setDefaultValue(self, defaultValue):
        self.defaultValue = defaultValue
    

    def getDefaultValue(self):
        return self.defaultValue
    

    # throws Exception
    def setDefault(self):
        self.setValue(self.getDefaultValue())
    

    def toString(self):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        stringBuffer.append("Name: ")
        stringBuffer.append(self.name)
        stringBuffer.append(" Min: ")
        stringBuffer.appendint(int(int(self.getMinValue())))
        stringBuffer.append(" Max: ")
        stringBuffer.appendint(int(int(self.getMaxValue())))
        stringBuffer.append(" Value: ")
        stringBuffer.appendint(int(int(self.getValue())))
        stringBuffer.append(" Default: ")
        stringBuffer.appendint(int(int(self.getDefaultValue())))
        stringBuffer.append(" Modifiable: ")
        stringBuffer.appendboolean(java_predicate(self, "isModifiable"))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    def setModifiable(self, modifiable):
        self.modifiable = modifiable
    

    def isModifiable(self):
        return self.modifiable
# from org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
# from org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
# from org.allbinary.logic.java.bool.BooleanFactory import BooleanFactory
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil


def _GameConfiguration_MIN_VALUE():
    return int(-2147483648)

lazy_static(GameConfiguration, "MIN_VALUE", _GameConfiguration_MIN_VALUE)

