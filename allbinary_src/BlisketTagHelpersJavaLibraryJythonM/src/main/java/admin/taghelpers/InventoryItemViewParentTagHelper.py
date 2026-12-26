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
# package admin.taghelpers

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import lazy_static


class InventoryItemViewParentTagHelper(object):
    instance = None
    

    @staticmethod
    def getInstance():
        return InventoryItemViewParentTagHelper.instance
    

    # throws Exception
    @java_hints(inventoryTag="HelperTag")
    def getInventoryItemView(self, inventoryTag):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
        from ab.taghelpers.ValidationViewHelper import ValidationViewHelper
        from ab.tags.HelperTag import HelperTag
        from ab.views.admin.inventory.InventoryItemView import InventoryItemView
        if inventoryTag is not None:
            self.checkForValidationViewHelper(inventoryTag.getHelper())
            validationViewHelper = inventoryTag.getHelper()
            viewObject = validationViewHelper.getViewObject()
            if viewObject.getTypeId() != InventoryItemView.TYPE_ID:
                stringBuffer = StringMaker()
                stringBuffer.append("Must have ")
                stringBuffer.append("InventoryItemView and not: ")
                stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(inventoryTag.getHelper())))
                raise Exception(unicode(stringBuffer))
            return viewObject
        else:
            raise Exception("Must have parent tag.")
    

    # throws Exception
    @java_hints(inventoryTag="HelperTag")
    def getDownloadableInventoryItemView(self, inventoryTag):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
        from ab.taghelpers.ValidationViewHelper import ValidationViewHelper
        from ab.tags.HelperTag import HelperTag
        from ab.views.admin.inventory.download.DownloadableInventoryItemView import DownloadableInventoryItemView
        if inventoryTag is not None:
            self.checkForValidationViewHelper(inventoryTag.getHelper())
            validationViewHelper = inventoryTag.getHelper()
            viewObject = validationViewHelper.getViewObject()
            if viewObject.getTypeId() != DownloadableInventoryItemView.TYPE_ID:
                stringBuffer = StringMaker()
                stringBuffer.append("Must have ")
                stringBuffer.append("DownloadableInventoryItemView and not: ")
                stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(inventoryTag.getHelper())))
                raise Exception(unicode(stringBuffer))
            return viewObject
        else:
            raise Exception("Must have parent tag.")
    

    # throws Exception
    @java_hints(inventoryTag="HelperTag")
    def getRequestMapInterface(self, inventoryTag):
        from ab.org.allbinary.logic.communication.http.request.RequestMapInterface import RequestMapInterface
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
        from ab.taghelpers.ValidationViewHelper import ValidationViewHelper
        from ab.tags.HelperTag import HelperTag
        from ab.views.admin.inventory.InventoryItemView import InventoryItemView
        from ab.views.admin.inventory.download.DownloadableInventoryItemView import DownloadableInventoryItemView
        if inventoryTag is not None:
            self.checkForValidationViewHelper(inventoryTag.getHelper())
            validationViewHelper = inventoryTag.getHelper()
            viewObject = validationViewHelper.getViewObject()
            if viewObject.getTypeId() != InventoryItemView.TYPE_ID and viewObject.getTypeId() != DownloadableInventoryItemView.TYPE_ID:
                stringBuffer = StringMaker()
                stringBuffer.append("Must have ")
                stringBuffer.append("specific TYPE_ID and not: ")
                stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(inventoryTag.getHelper())))
                raise Exception(unicode(stringBuffer))
            return viewObject
        else:
            raise Exception("Must have parent tag.")
    

    # throws Exception
    @java_hints(helperObject="object")
    def checkForValidationViewHelper(self, helperObject):
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.taghelpers.ValidationViewHelper import ValidationViewHelper
        if not (isinstance(helperObject, ValidationViewHelper)):
            stringBuffer = StringMaker()
            stringBuffer.append("Must have ")
            stringBuffer.append("ValidationViewHelper")
            stringBuffer.append("and not: ")
            stringBuffer.append(__import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_name"]).java_class_name(type(helperObject)))
            raise Exception(unicode(stringBuffer))
# from org.allbinary.logic.communication.http.request.RequestMapInterface import RequestMapInterface
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.visual.transform.TransformInterface import TransformInterface
# from taghelpers.ValidationViewHelper import ValidationViewHelper
# from tags.HelperTag import HelperTag
# from views.admin.inventory.InventoryItemView import InventoryItemView
# from views.admin.inventory.download.DownloadableInventoryItemView import DownloadableInventoryItemView


def _InventoryItemViewParentTagHelper_instance():
    return InventoryItemViewParentTagHelper()

lazy_static(InventoryItemViewParentTagHelper, "instance", _InventoryItemViewParentTagHelper_instance)

