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

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class Features(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        if "list_" not in vars(self): self.list_ = None
        if "defaultList" not in vars(self): self.defaultList = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if Features.SINGLETON is NullUtil.getInstance().NULL_OBJECT:
            Features.SINGLETON = Features()
        return Features.SINGLETON
    

    def __init__(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        Features._init_fields(self)
        self.list_ = BasicArrayListD()
        self.defaultList = BasicArrayListD()
        self.init()
    

    # throws Exception
    @java_hints(gameFeature="Feature")
    def addDefault(self, gameFeature):
        self.add(gameFeature)
        if not (self.defaultList.contains(gameFeature)):
            self.defaultList.add(gameFeature)
    

    # throws Exception
    @java_hints(gameFeature="Feature")
    def add(self, gameFeature):
        from ab.org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
        from ab.org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        if not (self.list_.contains(gameFeature)):
            self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append(unicode(gameFeature))), self, self.commonStrings.ADD)
            self.list_.add(gameFeature)
            GameFeatureEventHandler.getInstance().fireEvent(GameFeatureEvent(gameFeature, unicode(gameFeature)))
    

    # throws Exception
    @java_hints(gameFeature="Feature")
    def removeDefault(self, gameFeature):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append(unicode(gameFeature))), self, "removeDefault")
        self.remove(gameFeature)
        self.defaultList.remove(gameFeature)
    

    # throws Exception
    @java_hints(gameFeature="Feature")
    def remove(self, gameFeature):
        from ab.org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
        from ab.org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
        if self.list_.contains(gameFeature):
            self.logUtil.putF(self.commonStrings.START, self, self.commonStrings.REMOVE)
            self.list_.remove(gameFeature)
            GameFeatureEventHandler.getInstance().fireEvent(GameFeatureEvent(gameFeature, unicode(gameFeature)))
    

    def init(self):
        from ab.org.allbinary.game.configuration.feature.GameFeatureFactory import GameFeatureFactory
        from ab.org.allbinary.game.configuration.feature.InputFeatureFactory import InputFeatureFactory
        from ab.org.allbinary.game.configuration.feature.SensorFeatureFactory import SensorFeatureFactory
        from ab.org.allbinary.game.configuration.feature.TouchFeatureFactory import TouchFeatureFactory
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.game.configuration.feature.MainFeatureFactory import MainFeatureFactory
        from ab.org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
        from ab.org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
        from ab.org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
        try:
            gameFeatureFactory = GameFeatureFactory.getInstance()
            inputFeatureFactory = InputFeatureFactory.getInstance()
            sensorFeatureFactory = SensorFeatureFactory.getInstance()
            touchFeatureFactory = TouchFeatureFactory.getInstance()
            self.addDefault(gameFeatureFactory.ARTIFICIAL_INTELLEGENCE_PROCESSOR)
            self.addDefault(gameFeatureFactory.COLLIDABLE_INTERFACE_LAYER_PROCESSOR)
            self.addDefault(gameFeatureFactory.GAME_INPUT_LAYER_PROCESSOR)
            self.addDefault(gameFeatureFactory.TICKABLE_LAYER_PROCESSOR)
            self.addDefault(inputFeatureFactory.MULTI_KEY_PRESS)
            self.addDefault(inputFeatureFactory.REMOVE_DUPLICATE_KEY_PRESSES)
            self.addDefault(gameFeatureFactory.SCREEN_SHAKE)
            self.addDefault(gameFeatureFactory.POST_IMAGE_LOADING_MODIFICATION)
            operatingSystemInterface = OperatingSystemFactory.getInstance().getOperatingSystemInstance()
            if java_predicate(operatingSystemInterface, "isOverScan"):
                self.addDefault(sensorFeatureFactory.NO_ORIENTATION)
                self.addDefault(touchFeatureFactory.HIDE_SCREEN_BUTTONS)
            else:
                self.addDefault(sensorFeatureFactory.ORIENTATION_SENSORS)
                self.addDefault(touchFeatureFactory.AUTO_HIDE_SHOW_SCREEN_BUTTONS)
            self.addDefault(touchFeatureFactory.TOUCH_ENABLED)
            self.addDefault(MainFeatureFactory.getInstance().FULL_SCREEN)
            self.addDefault(MainFeatureFactory.getInstance().LOAD_ONDEMAND)
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            PreLogUtil.putOE(self.commonStrings.EXCEPTION, self, self.commonStrings.INIT, e)
    

    @java_hints(gameFeature="Feature")
    def isDefault(self, gameFeature):
        return self.defaultList.contains(gameFeature)
    

    @java_hints(gameFeature="Feature")
    def isFeature(self, gameFeature):
        return self.list_.contains(gameFeature)
    

    # throws Exception
    @java_hints(gameFeature="Feature")
    def toggle(self, gameFeature):
        if self.isFeature(gameFeature):
            self.remove(gameFeature)
        else:
            self.add(gameFeature)
# from org.allbinary.game.configuration.event.GameFeatureEvent import GameFeatureEvent
# from org.allbinary.game.configuration.event.GameFeatureEventHandler import GameFeatureEventHandler
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.communication.log.PreLogUtil import PreLogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.system.os.GenericOperatingSystem import GenericOperatingSystem
# from org.allbinary.logic.system.os.OperatingSystemFactory import OperatingSystemFactory
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


def _Features_SINGLETON():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(Features, "SINGLETON", _Features_SINGLETON)

