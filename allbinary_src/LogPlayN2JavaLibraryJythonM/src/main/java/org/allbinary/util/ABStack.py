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

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.util.Stack import Stack


@java_inherited_overloads
class ABStack(Stack):

    def __init__(self):
        super(ABStack, self).__init__()
    

    def push(self, item):
        return java_super_call(super(ABStack, self), "push", item)
    

    def pop(self):
        return java_super_call(super(ABStack, self), "pop")
    

    def peek(self):
        return java_super_call(super(ABStack, self), "peek")
    

    def empty(self):
        return java_super_call(super(ABStack, self), "empty")
    

    def search(self, obj):
        return java_super_call(super(ABStack, self), "search", obj)
    

    def removeElement(self, obj):
        return java_super_call(super(ABStack, self), "removeElement", obj)
# from jsinterop.annotations.JsType import JsType


