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
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
from ab.java.util.Vector import Vector


@java_inherited_overloads
class ABVector(Vector):

    def __init__(self):
        super(ABVector, self).__init__()
    

    @java_hints(minCapacity="int")
    def ensureCapacity(self, minCapacity):
        java_super_call(super(ABVector, self), "ensureCapacity", minCapacity)
    

    def capacity(self):
        return java_super_call(super(ABVector, self), "capacity")
    

    def size(self):
        return java_super_call(super(ABVector, self), "size")
    

    def isEmpty(self):
        return java_super_call(super(ABVector, self), "isEmpty")
    

    @java_hints(obj="object")
    def contains(self, obj):
        return java_super_call(super(ABVector, self), "contains", obj)
    

    @java_hints(obj="object")
    def indexOf(self, obj):
        return java_super_call(super(ABVector, self), "indexOf", obj)
    

    @java_hints(obj="object")
    def lastIndexOf(self, obj):
        return java_super_call(super(ABVector, self), "lastIndexOf", obj)
    

    @java_hints(index="int")
    def elementAt(self, index):
        return java_super_call(super(ABVector, self), "elementAt", index)
    

    def firstElement(self):
        return java_super_call(super(ABVector, self), "firstElement")
    

    def lastElement(self):
        return java_super_call(super(ABVector, self), "lastElement")
    

    @java_hints(obj="E", index="int")
    def setElementAt(self, obj, index):
        java_super_call(super(ABVector, self), "setElementAt", obj, index)
    

    @java_hints(index="int")
    def removeElementAt(self, index):
        java_super_call(super(ABVector, self), "removeElementAt", index)
    

    @java_hints(obj="E")
    def addElement(self, obj):
        java_super_call(super(ABVector, self), "addElement", obj)
    

    @java_hints(obj="E", index="int")
    def insertElementAt(self, obj, index):
        java_super_call(super(ABVector, self), "insertElementAt", obj, index)
    

    @java_hints(obj="object")
    def removeElement(self, obj):
        return java_super_call(super(ABVector, self), "removeElement", obj)
    

    def removeAllElements(self):
        java_super_call(super(ABVector, self), "removeAllElements")
    

    def clone(self):
        return java_super_call(super(ABVector, self), "clone")
    

    def toArray(self):
        return java_super_call(super(ABVector, self), "toArray")
    

    @java_hints(index="int", element="E")
    def set(self, index, element):
        return java_super_call(super(ABVector, self), "set", index, element)
    

    @java_hints(element="E")
    def add_j1(self, element):
        return java_super_call(super(ABVector, self), "add", element)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(obj="object")
    def remove_j1_1(self, obj):
        return java_super_call(super(ABVector, self), "remove", obj)
    

    @java_hints(index="int", element="E")
    def add_j2(self, index, element):
        java_super_call(super(ABVector, self), "add", index, element)

    def add(self, *args):
        implementation = ABVector.__dict__.get("add_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ABVector)(*args)
        return super(ABVector, self).add(*args)
    

    # Java overloaded method with the same parameter count: Python keeps the last definition
    @java_hints(index="int")
    def remove_j1_2(self, index):
        return java_super_call(super(ABVector, self), "remove", index)

    def remove(self, *args):
        if len(args) == 1 and True:
            return ABVector.__dict__["remove_j1_1"].__get__(self, ABVector)(*args)
        if len(args) == 1:
            return ABVector.__dict__["remove_j1_2"].__get__(self, ABVector)(*args)
        implementation = ABVector.__dict__.get("remove_j" + unicode(len(args)))
        if implementation is not None: return implementation.__get__(self, ABVector)(*args)
        return super(ABVector, self).remove(*args)
    

    def clear(self):
        java_super_call(super(ABVector, self), "clear")
    

    @java_hints(obj="object")
    def equals(self, obj):
        return java_super_call(super(ABVector, self), "equals", obj)

    @java_hints(other="object")
    def __eq__(self, other):
        return self.equals(other)
    

    def hashCode(self):
        return java_super_call(super(ABVector, self), "hashCode")

    def __hash__(self):
        return self.hashCode()
    

    def toString(self):
        return java_super_call(super(ABVector, self), "toString")

    def __str__(self):
        return self.toString()
    

    @java_hints(fromIndex="int", toIndex="int")
    def removeRange(self, fromIndex, toIndex):
        java_super_call(super(ABVector, self), "removeRange", fromIndex, toIndex)
# from jsinterop.annotations.JsType import JsType


