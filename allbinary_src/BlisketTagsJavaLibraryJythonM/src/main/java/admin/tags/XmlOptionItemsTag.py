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
from ab.admin.tags.TableTag import TableTag


@java_inherited_overloads
class XmlOptionItemsTag(TableTag):
    

    def __init__(self):
        from ab.admin.taghelpers.XmlOptionItemsHelperFactory import XmlOptionItemsHelperFactory
        from ab.admin.taghelpers.XmlOptionItemsRequestHelperFactory import XmlOptionItemsRequestHelperFactory
        super(XmlOptionItemsTag, self).__init__()
        self.setTagHelperFactory(XmlOptionItemsHelperFactory())
        self.setTagRequestHelperFactory(XmlOptionItemsRequestHelperFactory())
# from admin.taghelpers.XmlOptionItemsHelperFactory import XmlOptionItemsHelperFactory
# from admin.taghelpers.XmlOptionItemsRequestHelperFactory import XmlOptionItemsRequestHelperFactory


