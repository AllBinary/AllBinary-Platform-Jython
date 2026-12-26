# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DisposalUtil(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return DisposalUtil.instance
    

    @java_hints(image="Image")
    def disposeImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        pass
    

    @java_hints(resource="Resource")
    def disposeResource(self, resource):
        from ab.org.eclipse.swt.graphics.Resource import Resource
        if not (java_predicate(resource, "isDisposed")):
            resource.dispose()
# from javax.microedition.lcdui.Image import Image
# from org.eclipse.swt.graphics.Resource import Resource


def _DisposalUtil_instance():
    return DisposalUtil()

lazy_static(DisposalUtil, "instance", _DisposalUtil_instance)

