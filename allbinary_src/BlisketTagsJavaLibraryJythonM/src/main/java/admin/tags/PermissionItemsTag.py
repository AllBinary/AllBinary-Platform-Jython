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
# package admin.tags

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.admin.tags.TableTag import TableTag


@java_inherited_overloads
class PermissionItemsTag(TableTag):
    

    def __init__(self):
        from ab.admin.taghelpers.PermissionItemsHelperFactory import PermissionItemsHelperFactory
        from ab.admin.taghelpers.PermissionItemsRequestHelperFactory import PermissionItemsRequestHelperFactory
        super(PermissionItemsTag, self).__init__()
        self.setTagHelperFactory(PermissionItemsHelperFactory())
        self.setTagRequestHelperFactory(PermissionItemsRequestHelperFactory())
# from admin.taghelpers.PermissionItemsHelperFactory import PermissionItemsHelperFactory
# from admin.taghelpers.PermissionItemsRequestHelperFactory import PermissionItemsRequestHelperFactory


