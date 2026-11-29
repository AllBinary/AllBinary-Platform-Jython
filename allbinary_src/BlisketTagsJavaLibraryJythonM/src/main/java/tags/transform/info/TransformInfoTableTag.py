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
# package tags.transform.info

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.admin.tags.TableTag import TableTag


@java_inherited_overloads
class TransformInfoTableTag(TableTag):
    

    def __init__(self):
        from ab.taghelpers.transform.info.TransformInfoHelperFactory import TransformInfoHelperFactory
        super(TransformInfoTableTag, self).__init__()
        self.setTagHelperFactory(TransformInfoHelperFactory())
# from taghelpers.transform.info.TransformInfoHelperFactory import TransformInfoHelperFactory


