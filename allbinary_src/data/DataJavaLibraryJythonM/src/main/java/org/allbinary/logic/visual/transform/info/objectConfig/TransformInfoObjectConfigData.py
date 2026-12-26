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
# package org.allbinary.logic.visual.transform.info.objectConfig

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TransformInfoObjectConfigData(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings
        self.NAME = "OBJECTCONFIG_NAME"
        self.VARKEY = "$"
        self.UNCRYPTED_EXTENSION = CommonDataFileStrings.getInstance().UNCRYPTED_EXTENSION
        self.ENCRYPTED_EXTENSION = CommonDataFileStrings.getInstance().ENCRYPTED_EXTENSION
    

    @staticmethod
    def getInstance():
        return TransformInfoObjectConfigData.instance
    

    def __init__(self):
        TransformInfoObjectConfigData._init_fields(self)
# from org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings


def _TransformInfoObjectConfigData_instance():
    return TransformInfoObjectConfigData()

lazy_static(TransformInfoObjectConfigData, "instance", _TransformInfoObjectConfigData_instance)

