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
# package org.allbinary.layer

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LayerInterfaceFactory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.logUtil = LogUtil.getInstance()
        self.list_ = BasicArrayListUtil.getInstance().getImmutableInstance()
        self.HASHTABLE_LABEL = "Hashtable: "

    def __init__(self):
        LayerInterfaceFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return LayerInterfaceFactory.SINGLETON
    

    def init(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    # throws Exception
    @java_hints(hashtable="ABHashtable[object, object]", x="int", y="int", z="int")
    def getNexInstance(self, hashtable, x, y, z):
        from ab.org.allbinary.layer.Layer import Layer
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        commonStrings = CommonStrings.getInstance()
        self.logUtil.putF(unicode(StringMaker().append(self.HASHTABLE_LABEL).append(StringUtil.getInstance().toString(hashtable))), self, commonStrings.GET_INSTANCE)
        typeInteger = hashtable.get(Layer.ID)
        layerInterfaceFactoryInterface = self.list_.objectArray[int(typeInteger) - 1]
        return layerInterfaceFactoryInterface.getNextInstance(hashtable, x, y, z)
    

    @java_hints(layerInterfaceFactoryInterface="LayerInterfaceFactoryInterface")
    def add(self, layerInterfaceFactoryInterface):
        self.list_.add(layerInterfaceFactoryInterface)
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _LayerInterfaceFactory_SINGLETON():
    return LayerInterfaceFactory()

lazy_static(LayerInterfaceFactory, "SINGLETON", _LayerInterfaceFactory_SINGLETON)

