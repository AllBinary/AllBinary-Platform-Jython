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
# package org.allbinary.logic.visual.transform.template.customizer.widgets.logo

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class LogoData(object):
    instance = None

    def _init_fields(self):
        self.NAME = "LOGO_NAME"
        self.IMAGEPATH = "LOGO_IMAGE_PATH"
        self.IMAGEFILENAME = "LOGO_IMAGE_FILE_NAME"
        self.IMAGE = "LOGO_IMAGE"
    

    @staticmethod
    def getInstance():
        return LogoData.instance
    

    def __init__(self):
        LogoData._init_fields(self)


def _LogoData_instance():
    return LogoData()

lazy_static(LogoData, "instance", _LogoData_instance)

