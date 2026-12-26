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
# package org.allbinary.logic.communication.log

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round


#NoPlatform
class PreLogUtil(object):
    

    def __init__(self):
        pass
    

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str")
    def put(specialMessage, anyType, functionName):
        from ab.org.allbinary.logic.NullUtil import NullUtil
        PreLogUtil.putOE(specialMessage, anyType, functionName, NullUtil.getInstance().NULL_OBJECT)
    

    @staticmethod
    @java_hints(specialMessage="str", anyType="object", functionName="str", exception="object")
    def putOE(specialMessage, anyType, functionName, exception):
        raise RuntimeError()
    

    @staticmethod
    @java_hints(specialMessage="str", className="str", functionName="str", exception="object")
    def putSE(specialMessage, className, functionName, exception):
        raise RuntimeError()
# from org.allbinary.logic.NullUtil import NullUtil


