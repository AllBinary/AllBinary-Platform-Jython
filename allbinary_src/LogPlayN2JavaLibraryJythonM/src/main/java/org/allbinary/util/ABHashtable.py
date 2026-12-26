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

from ab.java.lang.JavaRuntimeStatic import java_equals
from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.util.Hashtable import Hashtable


@java_inherited_overloads
class ABHashtable(Hashtable):
    

    def __init__(self):
        super(ABHashtable, self).__init__()
    

    def size(self):
        return java_super_call(super(ABHashtable, self), "size")
    

    def isEmpty(self):
        return java_super_call(super(ABHashtable, self), "isEmpty")
    

    def elements(self):
        from ab.java.util.Enumeration import Enumeration
        return java_super_call(super(ABHashtable, self), "elements")
    

    @java_hints(value="object")
    def contains(self, value):
        return java_super_call(super(ABHashtable, self), "contains", value)
    

    @java_hints(value="object")
    def containsValue(self, value):
        return java_super_call(super(ABHashtable, self), "containsValue", value)
    

    @java_hints(key="object")
    def containsKey(self, key):
        return java_super_call(super(ABHashtable, self), "containsKey", key)
    

    @java_hints(key="object")
    def get(self, key):
        return java_super_call(super(ABHashtable, self), "get", key)
    

    def clear(self):
        java_super_call(super(ABHashtable, self), "clear")
    

    def clone(self):
        return java_super_call(super(ABHashtable, self), "clone")
    

    def toString(self):
        return java_super_call(super(ABHashtable, self), "toString")

    def __str__(self):
        return self.toString()
    

    @java_hints(obj="object")
    def equals(self, obj):
        return java_super_call(super(ABHashtable, self), "equals", obj)

    @java_hints(other="object")
    def __eq__(self, other):
        return self.equals(other)
    

    def hashCode(self):
        return java_super_call(super(ABHashtable, self), "hashCode")

    def __hash__(self):
        return self.hashCode()
# from java.util.Enumeration import Enumeration
# from jsinterop.annotations.JsType import JsType


