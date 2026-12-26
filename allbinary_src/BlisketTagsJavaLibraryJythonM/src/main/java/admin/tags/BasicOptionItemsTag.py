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
class BasicOptionItemsTag(TableTag):
    def _java_defaults(self):
        vars(self).setdefault("propertiesHashMap", None)

    def _init_fields(self):
        if "propertiesHashMap" not in vars(self): self.propertiesHashMap = None
    

    def __init__(self):
        BasicOptionItemsTag._java_defaults(self)
        from ab.admin.taghelpers.BasicOptionItemsHelperFactory import BasicOptionItemsHelperFactory
        from ab.admin.taghelpers.BasicOptionItemsRequestHelperFactory import BasicOptionItemsRequestHelperFactory
        super(BasicOptionItemsTag, self).__init__()
        BasicOptionItemsTag._init_fields(self)
        self.setTagHelperFactory(BasicOptionItemsHelperFactory())
        self.setTagRequestHelperFactory(BasicOptionItemsRequestHelperFactory())
# from java.util.HashMap import HashMap
# from admin.taghelpers.BasicOptionItemsHelperFactory import BasicOptionItemsHelperFactory
# from admin.taghelpers.BasicOptionItemsRequestHelperFactory import BasicOptionItemsRequestHelperFactory


