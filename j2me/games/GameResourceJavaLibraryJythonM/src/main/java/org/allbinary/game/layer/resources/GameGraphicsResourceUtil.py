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
# package org.allbinary.game.layer.resources

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class GameGraphicsResourceUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil = LogUtil.getInstance()
        self.SPRITE = "_sprite"
        self.QUARTER = "_quarter"
        self.name = StringUtil.getInstance().EMPTY_STRING
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GameGraphicsResourceUtil.instance is NullUtil.getInstance().NULL_OBJECT:
            GameGraphicsResourceUtil.instance = GameGraphicsResourceUtil()
        return GameGraphicsResourceUtil.instance
    

    def __init__(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        GameGraphicsResourceUtil._init_fields(self)
        try:
            self.name = self.getString()
        except (Exception, __import__('java.lang', fromlist=['Exception']).Exception) as e:
            commonStrings = CommonStrings.getInstance()
            self.logUtil.put(commonStrings.EXCEPTION, self, commonStrings.CONSTRUCTOR, e)
    

    # throws Exception
    def getString(self):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GraphicsFeature import GraphicsFeature
        from ab.org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
        graphicsFeatureFactory = GraphicsFeatureFactory.getInstance()
        graphicsFeature = graphicsFeatureFactory.NONE
        features = Features.getInstance()
        if features.isFeature(graphicsFeatureFactory.IMAGE_TO_ARRAY_GRAPHICS):
            graphicsFeature = graphicsFeatureFactory.IMAGE_TO_ARRAY_GRAPHICS
        elif features.isFeature(graphicsFeatureFactory.SPRITE_FULL_GRAPHICS):
            graphicsFeature = graphicsFeatureFactory.SPRITE_FULL_GRAPHICS
        elif features.isFeature(graphicsFeatureFactory.SPRITE_QUARTER_ROTATION_GRAPHICS):
            graphicsFeature = graphicsFeatureFactory.SPRITE_QUARTER_ROTATION_GRAPHICS
        elif features.isFeature(graphicsFeatureFactory.IMAGE_ROTATION_ON_THE_FLY):
            graphicsFeature = graphicsFeatureFactory.IMAGE_ROTATION_ON_THE_FLY
        return self.getStringForFeature(graphicsFeature)
    

    # throws Exception
    @java_hints(graphicsFeature="GraphicsFeature")
    def getStringForFeature(self, graphicsFeature):
        from ab.org.allbinary.game.configuration.feature.Features import Features
        from ab.org.allbinary.game.configuration.feature.GraphicsFeature import GraphicsFeature
        from ab.org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
        from ab.org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
        from ab.org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        stringBuffer = StringMaker()
        graphicsFeatureFactory = GraphicsFeatureFactory.getInstance()
        stringBuffer.delete(0, stringBuffer.length())
        features = Features.getInstance()
        if features.isFeature(graphicsFeatureFactory.VECTOR_GRAPHICS):
            pass
        elif features.isFeature(graphicsFeatureFactory.IMAGE_GRAPHICS):
            if graphicsFeature is graphicsFeatureFactory.IMAGE_TO_ARRAY_GRAPHICS or graphicsFeature is graphicsFeatureFactory.IMAGE_ROTATION_ON_THE_FLY:
                pass
            elif graphicsFeature is graphicsFeatureFactory.SPRITE_FULL_GRAPHICS:
                stringBuffer.append(self.SPRITE)
            elif graphicsFeature is graphicsFeatureFactory.SPRITE_QUARTER_ROTATION_GRAPHICS:
                stringBuffer.append(self.QUARTER)
                stringBuffer.append(self.SPRITE)
            else:
                raise Exception("None/Unknown Sub Image Resource Type Specified")
        elif java_predicate(OpenGLFeatureUtil.getInstance(), "isAnyThreed"):
            stringBuffer.append(CanvasStrings.getInstance().OBJ_MODEL)
        else:
            raise Exception("None/Unknown Main Image Resource Type Specified")
        return unicode(stringBuffer)
    

    def getName(self):
        return self.name
# from org.allbinary.game.configuration.feature.Features import Features
# from org.allbinary.game.configuration.feature.GraphicsFeature import GraphicsFeature
# from org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
# from org.allbinary.graphics.displayable.CanvasStrings import CanvasStrings
# from org.allbinary.graphics.opengles.OpenGLFeatureUtil import OpenGLFeatureUtil
# from org.allbinary.logic.NullUtil import NullUtil
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings


def _GameGraphicsResourceUtil_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GameGraphicsResourceUtil, "instance", _GameGraphicsResourceUtil_instance)

