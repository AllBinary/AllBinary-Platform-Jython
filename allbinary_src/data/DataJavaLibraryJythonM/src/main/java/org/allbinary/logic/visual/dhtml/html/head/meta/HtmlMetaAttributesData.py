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
# package org.allbinary.logic.visual.dhtml.html.head.meta

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class HtmlMetaAttributesData(object):
    instance = None

    def _init_fields(self):
        self.NAME_VALUE = "name"
        self.HTTP_EQUIV_VALUE = "http-equiv"
    

    @staticmethod
    def getInstance():
        return HtmlMetaAttributesData.instance
    

    def __init__(self):
        HtmlMetaAttributesData._init_fields(self)


def _HtmlMetaAttributesData_instance():
    return HtmlMetaAttributesData()

lazy_static(HtmlMetaAttributesData, "instance", _HtmlMetaAttributesData_instance)

