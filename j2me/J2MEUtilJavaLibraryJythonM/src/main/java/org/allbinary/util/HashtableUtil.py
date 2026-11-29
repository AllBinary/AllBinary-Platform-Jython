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
    

    def getKeysAsArray(self, hashtable):
        from ab.java.util.Enumeration import Enumeration
        objectArray = [None] * (hashtable.size())
        index = 0
        enumeration = hashtable.keys()
        while self.enumerationUtil.hasMoreElements(enumeration):
            index = index + 1
            objectArray[(index - 1)] = self.enumerationUtil.nextElement(enumeration)
        return objectArray
    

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

