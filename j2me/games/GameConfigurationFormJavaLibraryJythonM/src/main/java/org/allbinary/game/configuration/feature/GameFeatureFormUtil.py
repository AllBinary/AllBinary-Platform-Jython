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
# package org.allbinary.game.configuration.feature

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameFeatureFormUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.MIDPUtil import MIDPUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        self.logUtil = LogUtil.getInstance()
        self.meUtil = MIDPUtil.getInstance()

    def __init__(self):
        GameFeatureFormUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameFeatureFormUtil.instance
    

    @java_hints(hashtable="ABHashtable[object, object]", name="str", option="int")
    def getChoiceGroup(self, hashtable, name, option):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.javax.microedition.lcdui.NullImage import NullImage
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        stringMaker = StringMaker()
        choiceGroup = ChoiceGroup(name, option, StringUtil.getInstance().getArrayInstance(), NullImage.NULL_IMAGE_ARRAY)
        list_ = hashtable.get(name)
        features = Features.getInstance()
        ADD_CHOICE = ": Adding Choice: "
        GET_CHOICE_GROUP = "getChoiceGroup"
        size = list_.size()
        for index in range(0, size):
            gameFeature = list_.objectArray[index]
            stringMaker.delete(0, stringMaker.length())
            self.logUtil.putF(unicode(stringMaker.append(name).append(ADD_CHOICE).append(unicode(gameFeature))), self, GET_CHOICE_GROUP)
            choiceGroup.append(unicode(gameFeature), NullImage.NULL_IMAGE)
            if features.isFeature(gameFeature):
                choiceGroup.setSelectedIndex(index, True)
        return choiceGroup
    

    @java_hints(form="CommandForm", hashtable="ABHashtable[object, object]", option="int")
    def addChoiceGroup(self, form, hashtable, option):
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        stringMaker = StringMaker()
        ADDING_CHOICE_GROUP = "Adding Choice Group: "
        ADD_CHOICE_GROUP = "addChoiceGroup"
        size = hashtable.size()
        objectArray = HashtableUtil.getInstance().getKeysAsArray(hashtable)
        name = None
        for index in range(0, size):
            name = objectArray[index]
            stringMaker.delete(0, stringMaker.length())
            self.logUtil.putF(unicode(stringMaker.append(ADDING_CHOICE_GROUP).append(name)), self, ADD_CHOICE_GROUP)
            self.meUtil.appendItem(form, self.getChoiceGroup(hashtable, name, option))
    

    # throws Exception
    @java_hints(form="CommandForm")
    def setDefault(self, form):
        from ab.org.allbinary.game.configuration.feature.GameFeatureUtil import GameFeatureUtil
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.javax.microedition.lcdui.Item import Item
        from ab.org.allbinary.game.configuration.GameConfigurationGauge import GameConfigurationGauge
        from ab.org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
        from ab.org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
        size = form.size()
        for index in range(0, size):
            item = form.get(index)
            if isinstance(item, GameConfigurationGauge):
                GameConfigurationUtil.getInstance().setDefault(item)
            elif isinstance(item, ChoiceGroup):
                GameFeatureUtil.getInstance().setDefault(item)
# from javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
# from javax.microedition.lcdui.Item import Item
# from javax.microedition.lcdui.NullImage import NullImage
# from org.allbinary.MIDPUtil import MIDPUtil
# from org.allbinary.game.configuration.GameConfigurationGauge import GameConfigurationGauge
# from org.allbinary.game.configuration.GameConfigurationUtil import GameConfigurationUtil
# from org.allbinary.graphics.displayable.screen.CommandForm import CommandForm
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.HashtableUtil import HashtableUtil


def _GameFeatureFormUtil_instance():
    return GameFeatureFormUtil()

lazy_static(GameFeatureFormUtil, "instance", _GameFeatureFormUtil_instance)

