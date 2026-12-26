# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2006 AllBinary 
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
# package org.allbinary.game.layer.unit

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources


@java_inherited_overloads
class UnitGameResources(BasicGameResources):
    ICON = "_icon"
    BUILD = "_build"
    DESTROY = "_destroy"
    ICON_BUILD = None
    def _java_defaults(self):
        vars(self).setdefault("NAME", None)
        vars(self).setdefault("RESOURCE_ICON_ANIMATION", None)
        vars(self).setdefault("RESOURCE_ICON_BUILD", None)
        vars(self).setdefault("RESOURCE_ICON", None)
        vars(self).setdefault("ICON_SIZE", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.NAME = StringUtil.getInstance().EMPTY_STRING
        self.RESOURCE_ICON_ANIMATION = StringUtil.getInstance().EMPTY_STRING
        self.RESOURCE_ICON_BUILD = StringUtil.getInstance().EMPTY_STRING
        self.RESOURCE_ICON = StringUtil.getInstance().EMPTY_STRING
        self.ICON_SIZE = "_64_by_64.png"
    

    def __init__(self):
        UnitGameResources._java_defaults(self)
        super(UnitGameResources, self).__init__()
        UnitGameResources._init_fields(self)
    

    # throws Exception
    @java_hints(ROOT="str", sizeString="str")
    def append(self, ROOT, sizeString):
        from ab.org.allbinary.game.layer.resources.GameGraphicsResourceUtil import GameGraphicsResourceUtil
        java_super_call(super(UnitGameResources, self), "append", ROOT, sizeString)
        string = GameGraphicsResourceUtil.getInstance().getName()
        BasicGameResources.stringBuffer.delete(0, BasicGameResources.stringBuffer.length())
        BasicGameResources.stringBuffer.append(ROOT)
        BasicGameResources.stringBuffer.append(UnitGameResources.DESTROY)
        BasicGameResources.stringBuffer.append(string)
        BasicGameResources.stringBuffer.append(sizeString)
        self.RESOURCE_DESTROY = unicode(BasicGameResources.stringBuffer)
        BasicGameResources.stringBuffer.delete(0, BasicGameResources.stringBuffer.length())
        BasicGameResources.stringBuffer.append(UnitGameResources.ICON)
        BasicGameResources.stringBuffer.append(ROOT)
        self.RESOURCE_ICON_ANIMATION = unicode(BasicGameResources.stringBuffer)
        BasicGameResources.stringBuffer.delete(0, BasicGameResources.stringBuffer.length())
        BasicGameResources.stringBuffer.append(ROOT)
        BasicGameResources.stringBuffer.append(UnitGameResources.ICON)
        BasicGameResources.stringBuffer.append(string)
        BasicGameResources.stringBuffer.append(self.ICON_SIZE)
        self.RESOURCE_ICON = unicode(BasicGameResources.stringBuffer)
        BasicGameResources.stringBuffer.delete(0, BasicGameResources.stringBuffer.length())
        BasicGameResources.stringBuffer.append(ROOT)
        BasicGameResources.stringBuffer.append(UnitGameResources.ICON_BUILD)
        BasicGameResources.stringBuffer.append(string)
        BasicGameResources.stringBuffer.append(self.ICON_SIZE)
        self.RESOURCE_ICON_BUILD = unicode(BasicGameResources.stringBuffer)
    

    # throws Exception
    def getString(self):
        from ab.org.allbinary.game.layer.resources.GameGraphicsResourceUtil import GameGraphicsResourceUtil
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
        if java_predicate(AndroidUtil, "isAndroid"):
            return GameGraphicsResourceUtil.getInstance().getStringForFeature(GraphicsFeatureFactory.getInstance().SPRITE_QUARTER_ROTATION_GRAPHICS)
        else:
            return java_super_call(super(UnitGameResources, self), "getString")
# from org.allbinary.game.layer.resources.GameGraphicsResourceUtil import GameGraphicsResourceUtil
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
# from org.allbinary.logic.string.StringUtil import StringUtil


def _UnitGameResources_ICON_BUILD():
    return "_icon" + (UnitGameResources.BUILD if UnitGameResources.BUILD is not None else "null")

lazy_static(UnitGameResources, "ICON_BUILD", _UnitGameResources_ICON_BUILD)

