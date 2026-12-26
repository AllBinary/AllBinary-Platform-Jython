# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2025 AllBinary 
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
# package org.osgi.framework

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class NullServiceReferenceFactory(object):
    instance = None

    def _init_fields(self):
        self.NULL_SERVICE_REFERENCE = NullServiceReference()

    def __init__(self):
        NullServiceReferenceFactory._init_fields(self)
    

    @staticmethod
    def getInstance():
        return NullServiceReferenceFactory.instance
from ab.org.osgi.framework.NullServiceReference import NullServiceReference


def _NullServiceReferenceFactory_instance():
    return NullServiceReferenceFactory()

lazy_static(NullServiceReferenceFactory, "instance", _NullServiceReferenceFactory_instance)

