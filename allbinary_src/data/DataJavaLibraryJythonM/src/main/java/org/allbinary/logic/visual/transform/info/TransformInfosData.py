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
# package org.allbinary.logic.visual.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class TransformInfosData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "TRANSFORM_INFOS_NAME"
        self.GROUP = "TRANSFORM_INFOS_GROUP"
        self.ALL = "TRANSFORM_INFOS_ALL"
        self.PREVIEW = "TRANSFORM_INFOS_PREVIEW"
        self.SMALL_PREVIEW = "TRANSFORM_INFOS_SMALL_PREVIEW"
    

    def __init__(self):
        TransformInfosData._init_fields(self)
    

    @staticmethod
    def getInstance():
        return TransformInfosData.instance


def _TransformInfosData_instance():
    return TransformInfosData()

lazy_static(TransformInfosData, "instance", _TransformInfosData_instance)

