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
# package org.allbinary.game.ai

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class ArtificialIntelligenceInterfaceFactoryInterfaceFactory(object):
    SINGLETON = None

    def _init_fields(self):
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.list_ = BasicArrayListUtil.getInstance().getImmutableInstance()

    def __init__(self):
        ArtificialIntelligenceInterfaceFactoryInterfaceFactory._init_fields(self)
    

    def clear(self):
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        self.list_ = BasicArrayListD()
    

    @staticmethod
    def getInstance():
        return ArtificialIntelligenceInterfaceFactoryInterfaceFactory.SINGLETON
    

    @java_hints(hashtable="ABHashtable[object, object]")
    def getInstanceFromCollection(self, hashtable):
        from ab.org.allbinary.game.ai.BasicAI import BasicAI
        from ab.org.allbinary.util.ABHashtable import ABHashtable
        typeInteger = hashtable.get(BasicAI.ID)
        type_ = int(typeInteger)
        artificialIntelligenceInterfaceFactoryInterface = self.list_.objectArray[type_ - 1]
        return artificialIntelligenceInterfaceFactoryInterface
    

    @java_hints(artificialIntelligenceInterfaceFactoryInterface="ArtificialIntelligenceInterfaceFactoryInterface")
    def add(self, artificialIntelligenceInterfaceFactoryInterface):
        self.list_.add(artificialIntelligenceInterfaceFactoryInterface)
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _ArtificialIntelligenceInterfaceFactoryInterfaceFactory_SINGLETON():
    return ArtificialIntelligenceInterfaceFactoryInterfaceFactory()

lazy_static(ArtificialIntelligenceInterfaceFactoryInterfaceFactory, "SINGLETON", _ArtificialIntelligenceInterfaceFactoryInterfaceFactory_SINGLETON)

