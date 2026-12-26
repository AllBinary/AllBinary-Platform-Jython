# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2002 AllBinary 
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
# package org.allbinary.game.layer.geological.resources

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static
from ab.org.allbinary.game.layer.resources.BasicGameResources import BasicGameResources


@java_inherited_overloads
class GeologicalGameResources(BasicGameResources):
    instance = None
    

    @staticmethod
    def getInstance():
        from ab.org.allbinary.logic.NullUtil import NullUtil
        if GeologicalGameResources.instance is NullUtil.getInstance().NULL_OBJECT:
            GeologicalGameResources.instance = GeologicalGameResources()
        return GeologicalGameResources.instance
    

    def __init__(self):
        super(GeologicalGameResources, self).__init__()
        ROOT = "/resource"
        SMALL = "_20_by_20.png"
        MEDIUM = SMALL
        SIZE_FOUR = SMALL
        SIZE_FIVE = SMALL
        SIZE_SIX = SMALL
        SIZE = [SMALL, MEDIUM, SIZE_FOUR, SIZE_FIVE, SIZE_SIX]
        java_super_call(super(GeologicalGameResources, self), "init", ROOT, SIZE)
    

    # throws Exception
    @java_hints(ROOT="str", sizeString="str")
    def append(self, ROOT, sizeString):
        java_super_call(super(GeologicalGameResources, self), "append", ROOT, sizeString)
    

    # throws Exception
    def getString(self):
        from ab.org.allbinary.game.layer.resources.GameGraphicsResourceUtil import GameGraphicsResourceUtil
        from ab.org.allbinary.AndroidUtil import AndroidUtil
        from ab.org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
        if java_predicate(AndroidUtil, "isAndroid"):
            return GameGraphicsResourceUtil.getInstance().getStringForFeature(GraphicsFeatureFactory.getInstance().SPRITE_QUARTER_ROTATION_GRAPHICS)
        else:
            return java_super_call(super(GeologicalGameResources, self), "getString")
# from org.allbinary.game.layer.resources.GameGraphicsResourceUtil import GameGraphicsResourceUtil
# from org.allbinary.AndroidUtil import AndroidUtil
# from org.allbinary.game.configuration.feature.GraphicsFeatureFactory import GraphicsFeatureFactory
# from org.allbinary.logic.NullUtil import NullUtil


def _GeologicalGameResources_instance():
    from ab.org.allbinary.logic.NullUtil import NullUtil
    return NullUtil.getInstance().NULL_OBJECT

lazy_static(GeologicalGameResources, "instance", _GeologicalGameResources_instance)

