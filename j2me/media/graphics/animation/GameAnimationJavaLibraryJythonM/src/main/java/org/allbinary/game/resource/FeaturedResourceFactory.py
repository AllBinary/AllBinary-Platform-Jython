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
# package org.allbinary.game.resource

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string


class FeaturedResourceFactory(object):

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.logUtil = LogUtil.getInstance()
        self.list_ = BasicArrayListD()
        self.commonStrings = CommonStrings.getInstance()
        self.ANIMATION_FEATURES = "Animation Features: Vector: "
        self.IMAGE_LABEL = " Image: "
        self.IMAGE_GRAPHICS_ARRAY = "Image Array: "
        self.IMAGE_GRAPHICS_ROTATION = "Image Rotate: "
        self.SPRITE_QUARTER = " Sprite Quarter: "
        self.SPRITE_FULL = " Sprite Full: "
        self.IS_LOADING_LEVEL_LABEL = " isLoadingLevel "
        self.IS_FEATURE = " isFeature: "
        self.GAME_FEATURE_CONTROLLED = "GameFeatureControlledInterface: "
    

    def __init__(self):
        FeaturedResourceFactory._init_fields(self)
    

    # throws Exception
    @java_hints(level="int")
    def init(self, level):
        from ab.org.allbinary.game.resource.ResourceLoadingLevelFactory import ResourceLoadingLevelFactory
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GameFeatureControlledInterface import GameFeatureControlledInterface
        from ab.org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        size = self.list_.size()
        for index in range(0, size):
            featureInterface = self.list_.objectArray[index]
            isLoadingLevel = featureInterface.isLoadingLevel(level)
            isFeature = java_predicate(featureInterface, "isFeature")
            self.logUtil.putF(unicode(StringMaker().append(self.GAME_FEATURE_CONTROLLED).append(unicode(featureInterface)).append(self.IS_LOADING_LEVEL_LABEL).append(ResourceLoadingLevelFactory.getInstance().getLevelString(level)).append(CommonSeps.getInstance().COLON_SEP).appendboolean(isLoadingLevel).append(self.IS_FEATURE).appendboolean(isFeature)), self, self.commonStrings.INIT)
            if isLoadingLevel and isFeature:
                featureInterface.init(level)
        features = Features.getInstance()
        graphicsFeatureFactory = GraphicsFeatureFactory.getInstance()
        stringBuffer = StringMaker()
        stringBuffer.append(self.ANIMATION_FEATURES)
        stringBuffer.appendboolean(features.isFeature(graphicsFeatureFactory.VECTOR_GRAPHICS))
        stringBuffer.append(self.IMAGE_LABEL)
        stringBuffer.appendboolean(features.isFeature(graphicsFeatureFactory.IMAGE_GRAPHICS))
        self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.INIT)
        if features.isFeature(graphicsFeatureFactory.IMAGE_GRAPHICS):
            stringBuffer.delete(0, stringBuffer.length())
            stringBuffer.append(self.IMAGE_GRAPHICS_ARRAY)
            stringBuffer.appendboolean(features.isFeature(graphicsFeatureFactory.IMAGE_TO_ARRAY_GRAPHICS))
            stringBuffer.append(self.IMAGE_GRAPHICS_ROTATION)
            stringBuffer.appendboolean(features.isFeature(graphicsFeatureFactory.IMAGE_TO_ARRAY_GRAPHICS))
            stringBuffer.append(self.SPRITE_QUARTER)
            stringBuffer.appendboolean(features.isFeature(graphicsFeatureFactory.SPRITE_QUARTER_ROTATION_GRAPHICS))
            stringBuffer.append(self.SPRITE_FULL)
            stringBuffer.appendboolean(features.isFeature(graphicsFeatureFactory.SPRITE_FULL_GRAPHICS))
            self.logUtil.putF(unicode(stringBuffer), self, self.commonStrings.INIT)
    

    def clear(self):
        self.list_.clear()
    

    @java_hints(featureInterface="GameFeatureControlledInterface")
    def add(self, featureInterface):
        from ab.org.allbinary.game.configuration.feature.GameFeatureControlledInterface import GameFeatureControlledInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonLabels import CommonLabels
        self.logUtil.putF(unicode(StringMaker().append(CommonLabels.getInstance().START_LABEL).append(StringUtil.getInstance().toString(featureInterface))), self, self.commonStrings.ADD)
        self.list_.add(featureInterface)
    

    def getList(self):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        return self.list_
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GameFeatureControlledInterface import GameFeatureControlledInterface
# from org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonLabels import CommonLabels
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD


