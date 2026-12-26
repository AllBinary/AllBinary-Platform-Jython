# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2026 AllBinary 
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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.util.HashMap import HashMap


@java_inherited_overloads
class ABHashMap(HashMap):

    def __init__(self):
        super(ABHashMap, self).__init__()
    

    def size(self):
        return java_super_call(super(ABHashMap, self), "size")
    

    def isEmpty(self):
        return java_super_call(super(ABHashMap, self), "isEmpty")
    

    @java_hints(key="object")
    def get(self, key):
        return java_super_call(super(ABHashMap, self), "get", key)
    

    @java_hints(key="object")
    def containsKey(self, key):
        return java_super_call(super(ABHashMap, self), "containsKey", key)
    

    @java_hints(key="K", value="V")
    def put(self, key, value):
        return java_super_call(super(ABHashMap, self), "put", key, value)
    

    @java_hints(map="Map[object, object]")
    def putAll(self, map):
        from ab.java.util.Map import Map
        java_super_call(super(ABHashMap, self), "putAll", map)
    

    @java_hints(key="object")
    def remove(self, key):
        return java_super_call(super(ABHashMap, self), "remove", key)
    

    def clear(self):
        java_super_call(super(ABHashMap, self), "clear")
    

    @java_hints(value="object")
    def containsValue(self, value):
        return java_super_call(super(ABHashMap, self), "containsValue", value)
    

    def keySet(self):
        from ab.java.util.Set import Set
        return java_super_call(super(ABHashMap, self), "keySet")
    

    def entrySet(self):
        from ab.java.util.Map import Map
        from ab.java.util.Set import Set
        return java_super_call(super(ABHashMap, self), "entrySet")
    

    @java_hints(key="object", defaultValue="V")
    def getOrDefault(self, key, defaultValue):
        return java_super_call(super(ABHashMap, self), "getOrDefault", key, defaultValue)
    

    @java_hints(key="K", value="V")
    def putIfAbsent(self, key, value):
        return java_super_call(super(ABHashMap, self), "putIfAbsent", key, value)
    

    def clone(self):
        return java_super_call(super(ABHashMap, self), "clone")
# from java.util.Map import Map
# from java.util.Set import Set
# from jsinterop.annotations.JsType import JsType


