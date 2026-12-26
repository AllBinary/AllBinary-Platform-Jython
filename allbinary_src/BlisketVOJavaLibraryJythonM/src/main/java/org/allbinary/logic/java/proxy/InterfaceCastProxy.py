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
# package org.allbinary.logic.java.proxy

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.reflect.InvocationHandler import InvocationHandler


class InterfaceCastProxy(InvocationHandler):

    def _init_fields(self):
        if "anyType" not in vars(self): self.anyType = None
    

    @java_hints(anyType="object")
    def __init__(self, anyType):
        InterfaceCastProxy._init_fields(self)
        self.anyType = anyType
    

    @staticmethod
    @java_hints(anyType="object")
    def newInstance(anyType):
        return Proxy.newProxyInstance(__import__("ab.java.lang.ClassLoader", fromlist=["ClassLoader"]).ClassLoader.getSystemClassLoader(), type(anyType).getInterfaces(), InterfaceCastProxy(anyType))
    

    # throws Throwable
    @java_hints(proxyObject="object", proxyMethod="Method", proxyArgs="list[object]")
    def invoke(self, proxyObject, proxyMethod, proxyArgs):
        methodName = proxyMethod.getName()
        realMethod = type(self.anyType).getMethod(methodName, proxyMethod.getParameterTypes())
        if not (java_predicate(realMethod, "isAccessible")):
            realMethod.setAccessible(True)
        return proxyMethod.invoke(self.anyType, proxyArgs)
# from java.lang.reflect.Method import Method
# from java.lang.reflect.Proxy import Proxy


