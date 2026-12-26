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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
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
    

    @java_hints(name="str", defaultValue="int", minValue="int", maxValue="int")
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
    @java_hints(value="int")
    def setValue(self, value):
        from ab.org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
        from ab.org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        if not java_box_same(self.value, value):
            oldValue = self.value
            self.value = value
            GameFeatureEventHandler.getInstance().fireEvent(GameFeatureEvent(self, unicode(StringMaker().append(self.name).append(" value: from: ").appendint(int(oldValue)).append(" to ").appendint(int(self.value)))))
    

    def getValue(self):
        return self.value
    

    @java_hints(maxValue="int")
    def setMaxValue(self, maxValue):
        self.maxValue = maxValue
    

    def getMaxValue(self):
        return self.maxValue
    

    @java_hints(minValue="int")
    def setMinValue(self, minValue):
        self.minValue = minValue
    

    def getMinValue(self):
        return self.minValue
    

    @java_hints(name="str")
    def setName(self, name):
        self.name = name
    

    def getName(self):
        return self.name
    

    @java_hints(defaultValue="int")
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
        stringBuffer.appendint(int(self.getMinValue()))
        stringBuffer.append(" Max: ")
        stringBuffer.appendint(int(self.getMaxValue()))
        stringBuffer.append(" Value: ")
        stringBuffer.appendint(int(self.getValue()))
        stringBuffer.append(" Default: ")
        stringBuffer.appendint(int(self.getDefaultValue()))
        stringBuffer.append(" Modifiable: ")
        stringBuffer.appendboolean(java_predicate(self, "isModifiable"))
        return unicode(stringBuffer)

    def __str__(self):
        return self.toString()
    

    @java_hints(modifiable="bool")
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

