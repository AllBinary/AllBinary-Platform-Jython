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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm


@java_inherited_overloads
class GameOptionsForm(CommandForm):
    def _java_defaults(self):
        vars(self).setdefault("meUtil", None)

    def _init_fields(self):
        from ab.org.allbinary.MIDPUtil import MIDPUtil
        self.meUtil = MIDPUtil.getInstance()
    

    @java_hints(commandListener="CommandListener", title="str", backgrounBasicColor="BasicColor", foregroundBasicColor="BasicColor")
    def __init__(self, commandListener, title, backgrounBasicColor, foregroundBasicColor):
        GameOptionsForm._java_defaults(self)
        from ab.javax.microedition.lcdui.Choice import Choice
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.configuration.feature.GameFeatureChoiceGroups import GameFeatureChoiceGroups
        from ab.org.allbinary.game.configuration.feature.GameFeatureFormUtil import GameFeatureFormUtil
        from ab.org.allbinary.game.configuration.feature.GameFeatureItemStateListener import GameFeatureItemStateListener
        from ab.org.allbinary.graphics.color.BasicColor import BasicColor
        super(GameOptionsForm, self).__init__(commandListener, title, backgrounBasicColor, foregroundBasicColor)
        GameOptionsForm._init_fields(self)
        self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.CONSTRUCTOR)
        self.addConfiguration()
        gameFeatureFormUtil = GameFeatureFormUtil.getInstance()
        gameFeatureFormUtil.addChoiceGroup(self, GameFeatureChoiceGroups.getExclusiveInstance().get(), Choice.EXCLUSIVE)
        gameFeatureFormUtil.addChoiceGroup(self, GameFeatureChoiceGroups.getMultipleInstance().get(), Choice.MULTIPLE)
        self.initCommands(commandListener)
        self.setItemStateListener(GameFeatureItemStateListener(self))
        self.addTextFieldsIfSimulated()
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def closeClientInformation(self, abeClientInformation):
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        java_super_call(super(GameOptionsForm, self), "close")
        self.save(abeClientInformation)
    

    def addTextFieldsIfSimulated(self):
        from ab.org.allbinary.game.configuration.feature.GameFeatureChoiceGroups import GameFeatureChoiceGroups
        from ab.org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
        from ab.org.allbinary.input.gyro.OrientationData import OrientationData
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        key = OrientationData.getInstance().ORIENTATION_SENSOR_INPUT
        hashtable = GameFeatureChoiceGroups.getExclusiveInstance().get()
        if hashtable is not None:
            listCanBeNull = hashtable.get(key)
            if listCanBeNull is not None:
                list_ = listCanBeNull
                if list_.contains(SensorFeatureFactory.getInstance().SIMULATED_ORIENTATION_SENSORS):
                    self.addTextFields()
    

    def addTextFields(self):
        from ab.org.allbinary.game.configuration.GameConfigurationTextInput import GameConfigurationTextInput
        from ab.javax.microedition.lcdui.TextField import TextField
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        hashtable = GameConfigurationTextInput.getHashtable()
        size = hashtable.size()
        objectArray = HashtableUtil.getInstance().getKeysAsArray(hashtable)
        gameConfigurationTextInput = None
        textField = None
        for index in range(0, size):
            gameConfigurationTextInput = hashtable.get(objectArray[index])
            textField = TextField(gameConfigurationTextInput.getLabel(), gameConfigurationTextInput.getText(), 30, TextField.ANY)
            self.meUtil.appendItem(self, textField)
    

    def addConfiguration(self):
        from ab.org.allbinary.game.configuration.GameConfigurationSingleton import GameConfigurationSingleton
        from ab.org.allbinary.game.configuration.GameConfigurationGauge import GameConfigurationGauge
        from ab.javax.microedition.lcdui.Command import Command
        from ab.org.allbinary.game.configuration.feature.GameFeatureItemCommandListener import GameFeatureItemCommandListener
        from ab.org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        METHOD_NAME = "addConfiguration"
        NAME = "Name: "
        list_ = GameConfigurationSingleton.getInstance().getOptionsBasicArrayList()
        GAUGE_CHANGE = MyCommandsFactory.getInstance().GAUGE_CHANGE
        stringMaker = StringMaker()
        size = list_.size()
        gameConfiguration = None
        gauge = None
        for index in range(0, size):
            gameConfiguration = list_.objectArray[index]
            stringMaker.delete(0, stringMaker.length())
            self.logUtil.putF(unicode(stringMaker.append(NAME).append(unicode(gameConfiguration))), self, METHOD_NAME)
            gauge = GameConfigurationGauge(gameConfiguration)
            gauge.setDefaultCommand(GAUGE_CHANGE)
            gauge.setItemCommandListener(GameFeatureItemCommandListener(self))
            self.meUtil.appendItem(self, gauge)
    

    @java_hints(cmdListener="CommandListener")
    def initCommands(self, cmdListener):
        from ab.javax.microedition.lcdui.CommandListener import CommandListener
        from ab.org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
        gameCommandsFactory = GameCommandsFactory.getInstance()
        self.removeAllCommands()
        self.addCommand(gameCommandsFactory.CLOSE_OPTIONS)
        self.addCommand(gameCommandsFactory.DEFAULT_OPTIONS)
        self.setCommandListener(cmdListener)
    

    # throws Exception
    @java_hints(abeClientInformation="AbeClientInformationInterface")
    def save(self, abeClientInformation):
        from ab.org.allbinary.game.configuration.GameConfigurationGauge import GameConfigurationGauge
        from ab.org.allbinary.game.configuration.GameConfigurationTextInput import GameConfigurationTextInput
        from ab.org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
        from ab.org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
        from ab.org.allbinary.game.configuration.GameConfigurationCentral import GameConfigurationCentral
        from ab.javax.microedition.lcdui.Item import Item
        from ab.javax.microedition.lcdui.TextField import TextField
        from ab.org.allbinary.game.configuration.persistance.GameConfigurationPersistanceSingleton import GameConfigurationPersistanceSingleton
        from ab.org.allbinary.game.configuration.persistance.KeyValuePersistance import KeyValuePersistance
        from ab.org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        size = self.size()
        item = None
        for index in range(0, size):
            item = self.get(index)
            if isinstance(item, GameConfigurationGauge):
                GameConfigurationUtil.getInstance().update(item)
            elif isinstance(item, TextField):
                GameConfigurationTextInput.update(item)
        GameConfigurationUtil.getInstance().updateCompetitionValue()
        hashtable = StdUtil.getInstance().createHashtable()
        SCALE = GameConfigurationCentral.getInstance().SCALE
        hashtable.put(SCALE.getName(), java_str(int(SCALE.getValue())))
        keyValuePersistance = GameConfigurationPersistanceSingleton.getInstance()
        keyValuePersistance.clear()
        keyValuePersistance.loadAll(abeClientInformation)
        list_ = keyValuePersistance.getIds()
        keyValuePersistance.save(abeClientInformation, hashtable)
        size2 = list_.size()
        integer = None
        for index in range(0, size2):
            integer = list_.objectArray[index]
            keyValuePersistance.delete(abeClientInformation, int(integer))
# from javax.microedition.lcdui.Choice import Choice
# from javax.microedition.lcdui.Command import Command
# from javax.microedition.lcdui.CommandListener import CommandListener
# from javax.microedition.lcdui.Item import Item
# from javax.microedition.lcdui.TextField import TextField
# from org.allbinary.MIDPUtil import MIDPUtil
# from org.allbinary.game.commands.GameCommandsFactory import GameCommandsFactory
# from org.allbinary.game.configuration.feature.GameFeatureChoiceGroups import GameFeatureChoiceGroups
# from org.allbinary.game.configuration.feature.GameFeatureFormUtil import GameFeatureFormUtil
# from org.allbinary.game.configuration.feature.GameFeatureItemCommandListener import GameFeatureItemCommandListener
# from org.allbinary.game.configuration.feature.GameFeatureItemStateListener import GameFeatureItemStateListener
# from org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
# from org.allbinary.game.configuration.persistance.GameConfigurationPersistanceSingleton import GameConfigurationPersistanceSingleton
# from org.allbinary.game.configuration.persistance.KeyValuePersistance import KeyValuePersistance
# from org.allbinary.graphics.color.BasicColor import BasicColor
# from org.allbinary.graphics.displayable.command.MyCommandsFactory import MyCommandsFactory
# from org.allbinary.input.gyro.OrientationData import OrientationData
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.security.licensing.AbeClientInformationInterface import AbeClientInformationInterface
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.HashtableUtil import HashtableUtil
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


