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

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.game.resource.ResourceRelativeRelationshipFactoryInterface import ResourceRelativeRelationshipFactoryInterface


class ResourceRelativeRelationshipFactory(ResourceRelativeRelationshipFactoryInterface):

    def _init_fields(self):
        from ab.org.allbinary.logic.StdUtil import StdUtil
        from ab.org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil
        self.basicArrayListUtil = BasicArrayListUtil.getInstance()
        self.hashtable = StdUtil.getInstance().createHashtable()
        if "initialized" not in vars(self): self.initialized = False

    def __init__(self):
        ResourceRelativeRelationshipFactory._init_fields(self)
    

    # throws Exception
    @java_hints(level="int")
    def init(self, level):
        self.setInitialized(True)
    

    # throws Exception
    @java_hints(resource="str")
    def getResourceRelativeRelationshipList(self, resource):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        listCanBeNull = self.hashtable.get(resource)
        if listCanBeNull is None:
            return self.basicArrayListUtil.getImmutableInstance()
        return listCanBeNull
    

    # throws Exception
    @java_hints(resource="str", hardPoint="RelativeRelationship")
    def addResourceRelativeRelationship(self, resource, hardPoint):
        from ab.org.allbinary.graphics.RelativeRelationship import RelativeRelationship
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        from ab.org.allbinary.util.BasicArrayListD import BasicArrayListD
        list_ = self.getResourceRelativeRelationshipList(resource)
        if list_ is self.basicArrayListUtil.getImmutableInstance():
            list_ = BasicArrayListD()
        list_.add(hardPoint)
        self.hashtable.put(resource, list_)
    

    @java_hints(level="int")
    def isLoadingLevel(self, level):
        return False
    

    def isFeature(self):
        return False
    

    @java_hints(initialized="bool")
    def setInitialized(self, initialized):
        self.initialized = initialized
    

    def isInitialized(self):
        return self.initialized
# from org.allbinary.graphics.RelativeRelationship import RelativeRelationship
# from org.allbinary.logic.StdUtil import StdUtil
# from org.allbinary.util.ABHashtable import ABHashtable
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from org.allbinary.util.BasicArrayListUtil import BasicArrayListUtil


