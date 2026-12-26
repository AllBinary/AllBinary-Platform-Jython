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

from ab.java.lang.System import System
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class DisposalUtil(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.commonStrings = CommonStrings.getInstance()

    def __init__(self):
        DisposalUtil._init_fields(self)
    

    @staticmethod
    def getInstance():
        return DisposalUtil.instance
    

    @java_hints(image="Image")
    def disposeImage(self, image):
        from ab.javax.microedition.lcdui.Image import Image
        from ab.org.eclipse.swt.graphics.Resource import Resource
        from ab.org.microemu.device.swt.SwtMutableImage import SwtMutableImage
        if image is None:
            return
        if java_predicate(image, "isMutable"):
            mutableImage = image
            self.disposeResource(mutableImage.getImage())
        else:
            pass
    

    @java_hints(resource="Resource")
    def disposeResource(self, resource):
        from ab.org.eclipse.swt.graphics.Resource import Resource
        if not (java_predicate(resource, "isDisposed")):
            print((self.commonStrings.CLOSE if self.commonStrings.CLOSE is not None else "null"))
            resource.dispose()
# from javax.microedition.lcdui.Image import Image
# from org.allbinary.string.CommonStrings import CommonStrings
# from org.eclipse.swt.graphics.Resource import Resource
# from org.microemu.device.swt.SwtMutableImage import SwtMutableImage


def _DisposalUtil_instance():
    return DisposalUtil()

lazy_static(DisposalUtil, "instance", _DisposalUtil_instance)

