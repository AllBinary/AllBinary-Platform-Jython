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
# package org.allbinary.logic.visual.transform.info.template

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import lazy_static


class TransformInfoTemplateData(object):
    instance = None

    def _init_fields(self):
        self.UNCRYPTED_EXTENSION = "xsl"
        self.ENCRYPTED_EXTENSION = "abv"
    

    @staticmethod
    def getInstance():
        return TransformInfoTemplateData.instance
    

    def __init__(self):
        TransformInfoTemplateData._init_fields(self)


def _TransformInfoTemplateData_instance():
    return TransformInfoTemplateData()

lazy_static(TransformInfoTemplateData, "instance", _TransformInfoTemplateData_instance)

