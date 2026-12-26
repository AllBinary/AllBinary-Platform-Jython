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
# package views.admin.inventory.download

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_super_call
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.logic.control.validate.ValidationComponentInterface import ValidationComponentInterface
from ab.views.admin.inventory.download.DownloadableInventoryItemView import DownloadableInventoryItemView


@java_inherited_overloads
class NewValidationView(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(DownloadableInventoryItemView, ValidationComponentInterface))
    

    @java_hints(transformInfoInterface="TransformInfoInterface")
    def __init__(self, transformInfoInterface):
        from ab.org.allbinary.business.user.commerce.inventory.item.BasicItem import BasicItem
        from ab.org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
        from ab.org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        super(NewValidationView, self).__init__(transformInfoInterface, StringUtil.getInstance().EMPTY_STRING)
        self.itemInterface = BasicItem()
        self.downloadableItem = DownloadableItem(self.itemInterface.getId())
    

    def isValid(self):
        try:
            return True
        except Exception as e:
            return False
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    @java_hints(document="Document")
    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    def validationInfo(self):
        return "Error Creating New Downloadable Item"
    

    # throws Exception
    def getTransformInfoInterface(self):
        from ab.org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
        return java_super_call(super(NewValidationView, self), "getTransformInfoInterface")
# from org.allbinary.business.user.commerce.inventory.item.BasicItem import BasicItem
# from org.allbinary.business.user.commerce.inventory.item.ItemInterface import ItemInterface
# from org.allbinary.business.user.commerce.inventory.item.download.DownloadableItem import DownloadableItem
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.logic.visual.transform.info.TransformInfoInterface import TransformInfoInterface
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


