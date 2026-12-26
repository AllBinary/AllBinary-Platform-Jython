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
# package org.allbinary.media.graphics.geography.pathfinding

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class PathCacheFactory(object):
    pathFactory = None

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
        self.hashtable = StdUtil.getInstance().createHashtable()
    

    def __init__(self):
        PathCacheFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return PathCacheFactory.pathFactory
    

    def getSize(self):
        return self.hashtable.size()
    

    @java_hints(pathId="int", list_="BasicArrayList")
    def add(self, pathId, list_):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        self.hashtable.put(pathId, list_)
    

    @java_hints(pathId="int")
    def remove(self, pathId):
        self.hashtable.remove(pathId)
    

    # throws Exception
    def removeAll(self):
        self.hashtable.clear()
        if self.hashtable.size() > 0:
            raise Exception("Did not clear")
    

    # throws Exception
    @java_hints(pathIdInteger="int")
    def getOrCreate(self, pathIdInteger):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        listCanBeNull = self.hashtable.get(pathIdInteger)
        if listCanBeNull is None:
            listCanBeNull = self.basicArrayListUtil.getImmutableInstance()
        return listCanBeNull
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


def _PathCacheFactory_pathFactory():
    return PathCacheFactory()

lazy_static(PathCacheFactory, "pathFactory", _PathCacheFactory_pathFactory)

