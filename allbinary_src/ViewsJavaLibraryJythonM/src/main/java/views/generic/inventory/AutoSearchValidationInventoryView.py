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
# package views.generic.inventory

from __future__ import absolute_import, division, print_function, unicode_literals

from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.views.generic.inventory.InventorySearch import InventorySearch


@java_inherited_overloads
class AutoSearchValidationInventoryView(InventorySearch):
    

    def __init__(self, searchRequest):
        from ab.org.allbinary.logic.control.search.SearchRequest import SearchRequest
        super(AutoSearchValidationInventoryView, self).__init__(searchRequest)
    

    def isValid(self):
        return True
    

    def toValidationInfoDoc(self):
        from ab.org.w3c.dom.Document import Document
        return None
    

    def toValidationInfoNode(self, document):
        from ab.org.w3c.dom.Document import Document
        from ab.org.w3c.dom.Node import Node
        return None
    

    def validationInfo(self):
        return None
# from org.allbinary.logic.control.search.SearchRequest import SearchRequest
# from org.w3c.dom.Document import Document
# from org.w3c.dom.Node import Node


