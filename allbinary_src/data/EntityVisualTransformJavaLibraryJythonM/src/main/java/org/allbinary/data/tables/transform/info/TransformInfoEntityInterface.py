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
# package org.allbinary.data.tables.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.org.allbinary.data.tables.BasicDataTableInterface import BasicDataTableInterface


# Java interface
@java_inherited_overloads
class TransformInfoEntityInterface(BasicDataTableInterface):
    

    # throws Exception
    @java_hints(name="str", propertiesHashMap="HashMap", pageContext="PageContext")
    def get(self, name, propertiesHashMap, pageContext):
        from ab.java.util.HashMap import HashMap
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(storeName="str")
    def getObjectConfigs(self, storeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(storeName="str")
    def getNames(self, storeName):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    @java_hints(name="str")
    def delete(self, name):
        raise NotImplementedError()
    

    @java_hints(values="BasicArrayList")
    def insert(self, values):
        from ab.org.allbinary.util.BasicArrayList import BasicArrayList
        raise NotImplementedError()
    

    @java_hints(updatedValues="HashMap")
    def update(self, updatedValues):
        from ab.java.util.HashMap import HashMap
        raise NotImplementedError()
# from java.util.HashMap import HashMap
# from org.allbinary.util.BasicArrayList import BasicArrayList
# from org.allbinary.util.BasicArrayListD import BasicArrayListD
# from javax.servlet.jsp.PageContext import PageContext
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface


