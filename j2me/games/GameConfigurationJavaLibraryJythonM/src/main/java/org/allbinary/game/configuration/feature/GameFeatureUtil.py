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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameFeatureUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.TsUtil import TsUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil
        self.logUtil = LogUtil.getInstance()
        self.tsUtil = TsUtil.getInstance()
        self.enumerationUtil = EnumerationUtil.getInstance()
        self.ON_GAME_FEATURE_CHANGE = "onGameFeatureChange"
        self.GAME_FEATURE_CHANGED = "Game Feature Changed: "

    def __init__(self):
        GameFeatureUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return GameFeatureUtil.instance
    

    # throws Exception
    @java_hints(choiceGroup="ChoiceGroup")
    def setDefault(self, choiceGroup):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        METHOD_NAME = "setDefault"
        SELECTED_ARRAY_RETURN = "selectedArray_return["
        SELECTED_SEP = "] = "
        selectedArray_return = [False] * (choiceGroup.size())
        total = choiceGroup.getSelectedFlags(selectedArray_return)
        stringBuffer.append("Multiple Total Choices: ")
        stringBuffer.appendint(total)
        self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
        features = Features.getInstance()
        for index in range(0, len(selectedArray_return)):
            isSelected = selectedArray_return[index]
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(SELECTED_ARRAY_RETURN)
            stringBuffer.appendint(index)
            stringBuffer.append(SELECTED_SEP)
            stringBuffer.appendboolean(isSelected)
            self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
            selectedChoiceLabel = choiceGroup.getString(index)
            gameFeature = Feature.getInstance(selectedChoiceLabel)
            if features.isDefault(gameFeature):
                features.add(gameFeature)
                choiceGroup.setSelectedIndex(index, True)
            else:
                features.remove(gameFeature)
                choiceGroup.setSelectedIndex(index, False)
    

    # throws Exception
    @java_hints(choiceGroup="ChoiceGroup")
    def updateMultiple(self, choiceGroup):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        METHOD_NAME = "updateMultiple"
        SELECTED_ARRAY_RETURN = "selectedArray_return["
        SELECTED_SEP = "] = "
        selectedArray_return = [False] * (choiceGroup.size())
        total = choiceGroup.getSelectedFlags(selectedArray_return)
        stringBuffer.append("Multiple Total Choices: ")
        stringBuffer.appendint(total)
        self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
        features = Features.getInstance()
        for index in range(0, len(selectedArray_return)):
            isSelected = selectedArray_return[index]
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(SELECTED_ARRAY_RETURN)
            stringBuffer.appendint(index)
            stringBuffer.append(SELECTED_SEP)
            stringBuffer.appendboolean(isSelected)
            self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
            selectedChoiceLabel = choiceGroup.getString(index)
            gameFeature = Feature.getInstance(selectedChoiceLabel)
            if not (isSelected) and features.isFeature(gameFeature):
                features.remove(gameFeature)
            elif isSelected and not (features.isFeature(gameFeature)):
                features.add(gameFeature)
    

    # throws Exception
    @java_hints(choiceGroup="ChoiceGroup")
    def updateExclusiveForChoiceGroup(self, choiceGroup):
        from ab.javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        METHOD_NAME = "updateExclusive"
        SELECTED_ARRAY_RETURN = "selectedArray_return["
        SELECTED_SEP = "] = "
        selectedArray_return = [False] * (choiceGroup.size())
        total = choiceGroup.getSelectedFlags(selectedArray_return)
        stringBuffer.append("Exclusive Total Choices: 1==")
        stringBuffer.appendint(total)
        self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
        for index in range(0, len(selectedArray_return)):
            isSelected = selectedArray_return[index]
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(SELECTED_ARRAY_RETURN)
            stringBuffer.appendint(index)
            stringBuffer.append(SELECTED_SEP)
            stringBuffer.appendboolean(isSelected)
            self.logUtil.putF(unicode(stringBuffer), self, METHOD_NAME)
            if isSelected:
                selectedChoiceLabel = choiceGroup.getString(index)
                self.updateExclusive(selectedChoiceLabel)
    

    @java_hints(itemLabel="str")
    def isExclusive(self, itemLabel):
        from ab.org.allbinary.game.configuration.feature.GameFeatureChoiceGroups import GameFeatureChoiceGroups
        from ab.java.util.Enumeration import Enumeration
        enumeration = GameFeatureChoiceGroups.getExclusiveInstance().get().keys()
        name = None
        while self.enumerationUtil.hasMoreElements(enumeration):
            name = self.enumerationUtil.nextElement(enumeration)
            if ((itemLabel > name) - (itemLabel < name)) == 0:
                return True
        return False
    

    # throws Exception
    @java_hints(selectedChoiceLabel="str")
    def updateExclusive(self, selectedChoiceLabel):
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        from ab.org.allbinary.game.configuration.feature.GameFeatureChoiceGroups import GameFeatureChoiceGroups
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.HashtableUtil import HashtableUtil
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().ITEM_LABEL).append(selectedChoiceLabel)), self, "updateExclusive")
        gameFeature = Feature.getInstance(selectedChoiceLabel)
        hashtable = GameFeatureChoiceGroups.getExclusiveInstance().get()
        objectArray = HashtableUtil.getInstance().getKeysAsArray(hashtable)
        basicArrayList = None
        anyType = None
        size = len(objectArray)
        for index in range(0, size):
            anyType = objectArray[index]
            basicArrayList = hashtable.get(anyType)
            self.updateExclusiveList(gameFeature, basicArrayList)
    

    # throws Exception
    @java_hints(gameFeature="Feature", list_="BasicArrayList")
    def updateExclusiveList(self, gameFeature, list_):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        if list_.contains(gameFeature):
            features = Features.getInstance()
            addIndex = list_.indexOf(gameFeature)
            size = list_.size()
            for index in range(0, size):
                if addIndex != index:
                    features.remove(list_.objectArray[index])
                else:
                    features.add(list_.objectArray[index])
# from java.util.Enumeration import Enumeration
# from javax.microedition.lcdui.ChoiceGroup import ChoiceGroup
# from org.allbinary.TsUtil import TsUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.EnumerationUtil import EnumerationUtil
# from org.allbinary.util.HashtableUtil import HashtableUtil


def _GameFeatureUtil_instance():
    return GameFeatureUtil()

lazy_static(GameFeatureUtil, "instance", _GameFeatureUtil_instance)

