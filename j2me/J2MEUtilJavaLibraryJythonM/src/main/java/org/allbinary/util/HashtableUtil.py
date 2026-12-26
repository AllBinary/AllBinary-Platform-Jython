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
# package org.allbinary.util

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class HashtableUtil(object):
    instance = None

    def _init_fields(self):
        self.enumerationUtil = EnumerationUtil.getInstance()

    def __init__(self):
        HashtableUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return HashtableUtil.instance
    

    @java_hints(fromHashtable="ABHashtable[object, object]", hashtable="ABHashtable[object, object]")
    def putAll(self, fromHashtable, hashtable):
        from ab.java.util.Enumeration import Enumeration
        enumeration = fromHashtable.keys()
        keyCanBeNull = None
        valueCanBeNull = None
        while self.enumerationUtil.hasMoreElements(enumeration):
            keyCanBeNull = self.enumerationUtil.nextElement(enumeration)
            valueCanBeNull = hashtable.get(keyCanBeNull)
            if valueCanBeNull is None:
                pass
            else:
                hashtable.put(keyCanBeNull, valueCanBeNull)
    

    @java_hints(hashtable="ABHashtable[object, object]")
    def getKeysAsArray(self, hashtable):
        from ab.java.util.Enumeration import Enumeration
        objectArray = [None] * (hashtable.size())
        index = 0
        enumeration = hashtable.keys()
        while self.enumerationUtil.hasMoreElements(enumeration):
            objectArray[([index for index in (index + 1,)][0] - 1 if index < 1073741823 else ([index for index in (index + 1,)][0] - 1 if index != 2147483647 else [index for index in (-2147483648,)][0] + 4294967295))] = self.enumerationUtil.nextElement(enumeration)
        return objectArray
    

    @java_hints(hashtable="ABHashtable[object, object]")
    def getKeysAsList(self, hashtable):
        from ab.org.allbinary.util.BasicArrayListS import BasicArrayListS
        from ab.java.util.Enumeration import Enumeration
        list_ = BasicArrayListS(hashtable.size())
        enumeration = hashtable.keys()
        while self.enumerationUtil.hasMoreElements(enumeration):
            list_.add(self.enumerationUtil.nextElement(enumeration))
        return list_
# from java.util.Enumeration import Enumeration
# from jsinterop.annotations.JsType import JsType
from ab.org.allbinary.util.EnumerationUtil import EnumerationUtil


def _HashtableUtil_instance():
    return HashtableUtil()

lazy_static(HashtableUtil, "instance", _HashtableUtil_instance)

