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
# package org.allbinary.game.configuration.event

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.org.allbinary.game.configuration.event.GameFeatureListenerInterface import GameFeatureListenerInterface


class BaseChangedGameFeatureListener(GameFeatureListenerInterface):

    def _init_fields(self):
        from ab.org.allbinary.game.configuration.feature.GameFeatureUtil import GameFeatureUtil
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.gameFeatureUtil = GameFeatureUtil.getInstance()
        self.list_ = BasicArrayListD()
        self.changed = True

    def __init__(self):
        BaseChangedGameFeatureListener._init_fields(self)
    

    @java_hints(eventObject="AllBinaryEventObject")
    def onEvent(self, eventObject):
        from ab.org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
        from ab.org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        ForcedLogUtil.log(CommonStrings.getInstance().NOT_IMPLEMENTED, self)
    

    @java_hints(gameFeatureEvent="GameFeatureEvent")
    def onGameFeatureChange(self, gameFeatureEvent):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        self.logUtil.putF(unicode(StringMaker().append(self.gameFeatureUtil.GAME_FEATURE_CHANGED).append(gameFeatureEvent.getWhatChanged())), self, self.gameFeatureUtil.ON_GAME_FEATURE_CHANGE)
        self.list_.add(gameFeatureEvent.getGameOption())
        self.setChanged(True)
    

    @java_hints(gameFeature="Feature")
    def add(self, gameFeature):
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        self.list_.add(gameFeature)
    

    @java_hints(gameFeature="Feature")
    def remove(self, gameFeature):
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        self.list_.remove(gameFeature)
    

    @java_hints(initialized="bool")
    def setChanged(self, initialized):
        self.changed = initialized
        if not (java_predicate(self, "isChanged")):
            self.list_.clear()
    

    @java_hints(gameFeature="Feature")
    def isChangedFeature(self, gameFeature):
        from ab.org.allbinary.game.configuration.feature.Feature import Feature
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        isChanged = self.list_.contains(gameFeature)
        stringBuffer = StringMaker()
        stringBuffer.append("GameFeature: ")
        stringBuffer.append(StringUtil.getInstance().toString(gameFeature))
        stringBuffer.append(" isFeature: ")
        stringBuffer.appendboolean(Features.getInstance().isFeature(gameFeature))
        stringBuffer.append(" isChanged: ")
        stringBuffer.appendboolean(isChanged)
        self.logUtil.putF(unicode(stringBuffer), self, "isChanged")
        return isChanged
    

    def isChanged(self):
        return self.changed
# from org.allbinary.game.configuration.feature.Feature import Feature
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureUtil import GameFeatureUtil
# from org.allbinary.logic.communication.log.ForcedLogUtil import ForcedLogUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.util.event.AllBinaryEventObject import AllBinaryEventObject
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


