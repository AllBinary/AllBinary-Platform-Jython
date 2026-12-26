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
from ab.java.lang.JavaRuntimeStatic import lazy_static


class Feature(object):
    hashtable = None

    def _init_fields(self):
        if "name" not in vars(self): self.name = None
    

    @java_hints(name="str")
    def __init__(self, name):
        from ab.org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
        Feature._init_fields(self)
        self.name = name
        Feature.add(name, self)
        ChangedGameFeatureListener.getInstance().add(self)
    

    @staticmethod
    @java_hints(name="str")
    def getInstance(name):
        return Feature.hashtable.get(name)
    

    @staticmethod
    @java_hints(name="str", gameFeature="Feature")
    def add(name, gameFeature):
        Feature.hashtable.put(name, gameFeature)
    

    def toString(self):
        return self.getName()

    def __str__(self):
        return self.toString()
    

    def getName(self):
        return self.name
# from org.allbinary.game.configuration.event.ChangedGameFeatureListener import ChangedGameFeatureListener
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable


def _Feature_hashtable():
    from ab.org.allbinary.logic.StdUtil import StdUtil
    from ab.org.allbinary.util.ABHashtable import ABHashtable
    return StdUtil.getInstance().createHashtable()

lazy_static(Feature, "hashtable", _Feature_hashtable)

