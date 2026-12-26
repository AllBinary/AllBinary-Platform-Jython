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
# package org.allbinary.logic.util.cache

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


# Java interface
class CacheInterface(object):
    

    # throws Exception
    @java_hints(cacheableInterface="CacheableInterface")
    def add(self, cacheableInterface):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
    

    # throws Exception
    @java_hints(cacheableInterfaces="list[CacheableInterface]")
    def addArray(self, cacheableInterfaces):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
    

    # throws Exception
    def clear(self):
        from ab.jsinterop.annotations.JsMethod import JsMethod
        raise NotImplementedError()
# from jsinterop.annotations.JsType import JsType
# from jsinterop.annotations.JsMethod import JsMethod


