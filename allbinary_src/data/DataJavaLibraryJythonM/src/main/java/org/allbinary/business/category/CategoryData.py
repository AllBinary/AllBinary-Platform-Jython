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
# package org.allbinary.business.category

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import lazy_static


class CategoryData(object):
    instance = None

    def _init_fields(self):
        from ab.org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings
        self.PARENT = "CATEGORY_PARENT"
        self.NAME = "CATEGORY_NAME"
        self.PATH = "CATEGORY_PATH"
        self.LABEL = "CATEGORY_LABEL"
        self.VIEW = "CATEGORY_VIEW_CATEGORY"
        self.LEVEL = "CATEGORY_LEVEL"
        self.REQUEST = "request"
        self.ROOTCATEGORY = "Category"
        self.UNCRYPTED_EXTENSION = CommonDataFileStrings.getInstance().UNCRYPTED_EXTENSION
        self.ENCRYPTED_EXTENSION = CommonDataFileStrings.getInstance().ENCRYPTED_EXTENSION
    

    @staticmethod
    def getInstance():
        return CategoryData.instance
    

    def __init__(self):
        CategoryData._init_fields(self)
# from org.allbinary.logic.io.file.CommonDataFileStrings import CommonDataFileStrings


def _CategoryData_instance():
    return CategoryData()

lazy_static(CategoryData, "instance", _CategoryData_instance)

