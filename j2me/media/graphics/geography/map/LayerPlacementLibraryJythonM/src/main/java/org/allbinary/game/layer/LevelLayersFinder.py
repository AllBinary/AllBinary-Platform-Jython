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
# package org.allbinary.game.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LevelLayersFinder(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil
        self.enumerationUtil = EnumerationUtil.getInstance()

    def __init__(self):
        LevelLayersFinder._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LevelLayersFinder.instance
    

    @java_hints(hashtable="ABHashtable[object, object]")
    def get(self, hashtable):
        from ab.java.util.Enumeration import Enumeration
        from ab.org.allbinary.layer.Layer import Layer
        from ab.org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        smallIntegerSingletonFactory = SmallIntegerSingletonFactory.getInstance()
        list_ = BasicArrayListD()
        enumeration = hashtable.keys()
        layerHashtableCanBeNull = None
        integerCanBeNull = None
        cachedIntegerCanBeNull = None
        while self.enumerationUtil.hasMoreElements(enumeration):
            layerHashtableCanBeNull = hashtable.get(self.enumerationUtil.nextElement(enumeration))
            integerCanBeNull = layerHashtableCanBeNull.get(Layer.ID)
            cachedIntegerCanBeNull = smallIntegerSingletonFactory.getAt(int(integerCanBeNull))
            if not (list_.contains(cachedIntegerCanBeNull)):
                list_.add(cachedIntegerCanBeNull)
        return list_
# from java.util.Enumeration import Enumeration
# from org.allbinary.layer.Layer import Layer
# from org.allbinary.logic.math.SmallIntegerSingletonFactory import SmallIntegerSingletonFactory
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.EnumerationUtil import EnumerationUtil


def _LevelLayersFinder_instance():
    return LevelLayersFinder()

lazy_static(LevelLayersFinder, "instance", _LevelLayersFinder_instance)

