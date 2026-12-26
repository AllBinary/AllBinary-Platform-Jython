# -*- coding: utf-8 -*-
# 
# AllBinary Open License Version 1 
# Copyright (c) 2022 AllBinary 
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
# package org.allbinary.image.gui

from __future__ import absolute_import, division, print_function, unicode_literals
from ab.java.lang.JavaRuntimeStatic import java_hints

from ab.java.lang.JavaThread import JavaThread
from ab.java.lang.JavaRuntimeStatic import java_inherited_overloads
from ab.java.lang.JavaRuntimeStatic import java_predicate
from ab.java.lang.JavaRuntimeStatic import java_str, java_float_str, java_double_str, java_idiv, java_ldiv, java_irem, java_fdiv, java_frem, java_d2i, java_d2l, java_string_hash, java_compare_to, java_box_same, java_box_hash, java_unbox, java_round
from ab.java.lang.JavaRuntimeStatic import java_substring, java_last_index_of, java_split, java_get_bytes, java_new_string, java_int_to_string
from ab.java.lang.JavaRuntimeStatic import java_index_of, java_trim, java_new_string, java_string_call, java_parse_int
import threading
from ab.java.lang.JavaRuntimeStatic import java_bases
from ab.org.allbinary.media.image.ImageProcessedVisitor import ImageProcessedVisitor
# from javax.swing.JPanel import JPanel


@java_inherited_overloads
class CanvasImageJPanel(object):
    __metaclass__ = __import__("ab.java.lang.JavaRuntimeStatic", fromlist=["java_class_with_bases"]).java_class_with_bases(java_bases(JPanel, ImageProcessedVisitor))
    def _java_defaults(self):
        vars(self).setdefault("logUtil", None)
        vars(self).setdefault("commonStrings", None)
        vars(self).setdefault("commonSeps", None)
        vars(self).setdefault("imageStrings", None)
        vars(self).setdefault("imageProcessorInput", None)
        vars(self).setdefault("result", None)
        vars(self).setdefault("generateJButton", None)
        vars(self).setdefault("heightReductionTextField", None)
        vars(self).setdefault("heightReductionTextField1", None)
        vars(self).setdefault("jLabel4", None)
        vars(self).setdefault("jLabel5", None)
        vars(self).setdefault("jLabel6", None)
        vars(self).setdefault("jLabel7", None)
        vars(self).setdefault("jLabel8", None)
        vars(self).setdefault("jPanel1", None)
        vars(self).setdefault("jPanel2", None)
        vars(self).setdefault("widthReductionTextField", None)
        vars(self).setdefault("widthReductionTextField1", None)
        vars(self).setdefault("writeOverOriginalJCheckBox", None)

    def _init_fields(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.ImageStrings import ImageStrings
        from ab.org.allbinary.string.CommonSeps import CommonSeps
        from ab.org.allbinary.string.CommonStrings import CommonStrings
        self.logUtil = LogUtil.getInstance()
        self.commonStrings = CommonStrings.getInstance()
        self.commonSeps = CommonSeps.getInstance()
        self.imageStrings = ImageStrings.getInstance()
        if "imageProcessorInput" not in vars(self): self.imageProcessorInput = None
        if "result" not in vars(self): self.result = None
        if "generateJButton" not in vars(self): self.generateJButton = None
        if "heightReductionTextField" not in vars(self): self.heightReductionTextField = None
        if "heightReductionTextField1" not in vars(self): self.heightReductionTextField1 = None
        if "jLabel4" not in vars(self): self.jLabel4 = None
        if "jLabel5" not in vars(self): self.jLabel5 = None
        if "jLabel6" not in vars(self): self.jLabel6 = None
        if "jLabel7" not in vars(self): self.jLabel7 = None
        if "jLabel8" not in vars(self): self.jLabel8 = None
        if "jPanel1" not in vars(self): self.jPanel1 = None
        if "jPanel2" not in vars(self): self.jPanel2 = None
        if "widthReductionTextField" not in vars(self): self.widthReductionTextField = None
        if "widthReductionTextField1" not in vars(self): self.widthReductionTextField1 = None
        if "writeOverOriginalJCheckBox" not in vars(self): self.writeOverOriginalJCheckBox = None
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def __init__(self, imageProcessorInput):
        CanvasImageJPanel._java_defaults(self)
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        super(CanvasImageJPanel, self).__init__()
        CanvasImageJPanel._init_fields(self)
        self.initComponents()
        self.imageProcessorInput = imageProcessorInput
    

    def process(self):
        from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
        from ab.org.allbinary.media.image.CanvasExpandUtil import CanvasExpandUtil
        from ab.org.allbinary.media.image.CanvasTrimUtil import CanvasTrimUtil
        _java_listener_owner = self
        class _JavaListenerN66627(JavaThread):
            
            

            def run(self):
                from ab.org.allbinary.logic.communication.log.LogUtil import LogUtil
                from ab.org.allbinary.media.image.CanvasExpandUtil import CanvasExpandUtil
                from ab.org.allbinary.media.image.CanvasTrimUtil import CanvasTrimUtil
                logUtil = LogUtil.getInstance()
                try:
                    canvasTrimUtil = CanvasTrimUtil.getInstance()
                    canvasExpandUtil = CanvasExpandUtil.getInstance()
                    leftReduction = int(_java_listener_owner.widthReductionTextField1.getText())
                    topReduction = int(_java_listener_owner.heightReductionTextField1.getText())
                    widthReduction = int(_java_listener_owner.widthReductionTextField.getText())
                    heightReduction = int(_java_listener_owner.heightReductionTextField.getText())
                    if leftReduction <= 0 or topReduction <= 0 or widthReduction <= 0 or heightReduction <= 0:
                        canvasTrimUtil.process(_java_listener_owner.getImageProcessorInput(), (_jw if [_jw for _jw in (-leftReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (-topReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (-widthReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), (_jw if [_jw for _jw in (-heightReduction,)][0] <= 1073741823 and _jw >= -1073741823 else ((_jw + 0x80000000) & 0xFFFFFFFF) - 0x80000000), _java_listener_owner)
                    else:
                        canvasExpandUtil.process(_java_listener_owner.getImageProcessorInput(), leftReduction, topReduction, _java_listener_owner)
                except Exception as e:
                    logUtil.put(_java_listener_owner.commonStrings.EXCEPTION, self, _java_listener_owner.commonStrings.RUN, e)
        _JavaListenerN66627()
            .start()
    

    def initComponents(self):
        from ab.org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
        self.writeOverOriginalJCheckBox = JCheckBox()
        _java_listener_owner = self
        class _JavaListenerN67525(JPanel):
            
            

            @java_hints(graphics="Graphics")
            def paint(self, graphics):
                if _java_listener_owner.result is not None:
                    graphics.drawImage(_java_listener_owner.result, 0, 0, _java_listener_owner.result.getWidth(None), _java_listener_owner.result.getHeight(None), None)
        self.jPanel1 = _JavaListenerN67525()
            
        self.generateJButton = JButton()
        self.jLabel4 = JLabel()
        self.jPanel2 = JPanel()
        self.jLabel5 = JLabel()
        self.widthReductionTextField = JTextField()
        self.jLabel6 = JLabel()
        self.heightReductionTextField = JTextField()
        self.widthReductionTextField1 = JTextField()
        self.jLabel7 = JLabel()
        self.jLabel8 = JLabel()
        self.heightReductionTextField1 = JTextField()
        self.writeOverOriginalJCheckBox.setSelected(True)
        self.writeOverOriginalJCheckBox.setText("Write Over Original")
        _java_listener_owner = self
        class _JavaListenerN68167(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "writeOverOriginalJCheckBoxActionPerformed") else _java_listener_owner).writeOverOriginalJCheckBoxActionPerformed(evt)
        self.writeOverOriginalJCheckBox.addActionListener(_JavaListenerN68167()
            )
        jPanel1Layout = GroupLayout(self.jPanel1)
        self.jPanel1.setLayout(jPanel1Layout)
        jPanel1Layout.setHorizontalGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 0, 32767))
        jPanel1Layout.setVerticalGroup(jPanel1Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGap(0, 196, 32767))
        self.generateJButton.setText("Generate")
        _java_listener_owner = self
        class _JavaListenerN68595(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "generateJButtonActionPerformed") else _java_listener_owner).generateJButtonActionPerformed(evt)
        self.generateJButton.addActionListener(_JavaListenerN68595()
            )
        self.jLabel4.setText("Results:")
        self.jLabel5.setText("Right:")
        self.widthReductionTextField.setText(CommonPhoneStrings.getInstance().ZERO)
        _java_listener_owner = self
        class _JavaListenerN68814(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "widthReductionTextFieldActionPerformed") else _java_listener_owner).widthReductionTextFieldActionPerformed(evt)
        self.widthReductionTextField.addActionListener(_JavaListenerN68814()
            )
        self.jLabel6.setText("Bottom")
        self.heightReductionTextField.setText(CommonPhoneStrings.getInstance().ZERO)
        self.widthReductionTextField1.setText(CommonPhoneStrings.getInstance().ZERO)
        _java_listener_owner = self
        class _JavaListenerN69053(ActionListener):
            
            

            @java_hints(evt="ActionEvent")
            def actionPerformed(self, evt):
                (self if hasattr(self, "widthReductionTextField1ActionPerformed") else _java_listener_owner).widthReductionTextField1ActionPerformed(evt)
        self.widthReductionTextField1.addActionListener(_JavaListenerN69053()
            )
        self.jLabel7.setText("Top")
        self.jLabel8.setText("Left:")
        self.heightReductionTextField1.setText(CommonPhoneStrings.getInstance().ZERO)
        jPanel2Layout = GroupLayout(self.jPanel2)
        self.jPanel2.setLayout(jPanel2Layout)
        jPanel2Layout.setHorizontalGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(jPanel2Layout.createSequentialGroup().addContainerGap().addComponent(self.jLabel8).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.widthReductionTextField1, GroupLayout.PREFERRED_SIZE, 41, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel5).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.widthReductionTextField, GroupLayout.PREFERRED_SIZE, 41, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel7).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.heightReductionTextField1, GroupLayout.PREFERRED_SIZE, 46, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel6).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.heightReductionTextField, GroupLayout.PREFERRED_SIZE, 46, GroupLayout.PREFERRED_SIZE).addContainerGap(140, 32767)))
        jPanel2Layout.setVerticalGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(GroupLayout.Alignment.TRAILING, jPanel2Layout.createSequentialGroup().addGap(0, 16, 32767).addGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel6).addComponent(self.heightReductionTextField, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel8).addComponent(self.widthReductionTextField1, GroupLayout.PREFERRED_SIZE, 22, GroupLayout.PREFERRED_SIZE).addComponent(self.jLabel7).addComponent(self.heightReductionTextField1, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE)).addGroup(jPanel2Layout.createParallelGroup(GroupLayout.Alignment.BASELINE).addComponent(self.jLabel5).addComponent(self.widthReductionTextField, GroupLayout.PREFERRED_SIZE, 22, GroupLayout.PREFERRED_SIZE)))))
        layout = GroupLayout(self)
        self.setLayout(layout)
        layout.setHorizontalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.jPanel2, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767).addGap(78, 78, 78)).addGroup(layout.createSequentialGroup().addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addContainerGap().addComponent(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767)).addGroup(layout.createSequentialGroup().addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.jLabel4).addGroup(layout.createSequentialGroup().addComponent(self.writeOverOriginalJCheckBox).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.generateJButton))).addGap(0, 0, 32767))).addContainerGap()))
        layout.setVerticalGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addGroup(layout.createSequentialGroup().addComponent(self.jPanel2, GroupLayout.PREFERRED_SIZE, GroupLayout.DEFAULT_SIZE, GroupLayout.PREFERRED_SIZE).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addGroup(layout.createParallelGroup(GroupLayout.Alignment.LEADING).addComponent(self.generateJButton).addComponent(self.writeOverOriginalJCheckBox)).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jLabel4).addPreferredGap(LayoutStyle.ComponentPlacement.RELATED).addComponent(self.jPanel1, GroupLayout.DEFAULT_SIZE, GroupLayout.DEFAULT_SIZE, 32767)))
    

    @java_hints(evt="ActionEvent")
    def writeOverOriginalJCheckBoxActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def generateJButtonActionPerformed(self, evt):
        self.process()
    

    @java_hints(evt="ActionEvent")
    def widthReductionTextFieldActionPerformed(self, evt):
        pass
    

    @java_hints(evt="ActionEvent")
    def widthReductionTextField1ActionPerformed(self, evt):
        pass
    

    def getImageProcessorInput(self):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        return self.imageProcessorInput
    

    @java_hints(imageProcessorInput="ImageProcessorInput")
    def setImageProcessorInput(self, imageProcessorInput):
        from ab.org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
        self.imageProcessorInput = imageProcessorInput
    

    # throws IOException
    @java_hints(generatedBufferedImage="BufferedImage", name="str", index="int")
    def visit(self, generatedBufferedImage, name, index):
        from ab.java.io.File import File
        from ab.org.allbinary.logic.string.StringMaker import StringMaker
        from ab.org.allbinary.logic.string.StringUtil import StringUtil
        self.logUtil.putF(self.commonStrings.VISIT, self, self.commonStrings.VISIT)
        self.result = generatedBufferedImage
        self.getParent().repaint()
        file = self.imageProcessorInput.getFiles()[index]
        if not (java_predicate(self.writeOverOriginalJCheckBox, "isSelected")):
            filePath = file.getAbsolutePath()
            extensionIndex = filePath.find(self.imageStrings.PNG_EXTENSION)
            filePath = unicode(StringMaker().append(java_substring(filePath, 0, extensionIndex)).append(self.commonSeps.UNDERSCORE).append(name).append(self.imageStrings.PNG_EXTENSION))
            file = File(filePath)
        isWritten = ImageIO.write(self.result, self.imageStrings.PNG, file)
        self.logUtil.putF(unicode(StringMaker().append("File: ").append(StringUtil.getInstance().toString(file)).append(" Wrote: ").appendboolean(isWritten)), self, self.commonStrings.RUN)
# from java.awt.Graphics import Graphics
# from java.awt.image.BufferedImage import BufferedImage
# from java.awt.image.RenderedImage import RenderedImage
# from java.io.File import File
# from java.io.IOException import IOException
# from javax.imageio.ImageIO import ImageIO
# from org.allbinary.logic.communication.log.LogUtil import LogUtil
# from org.allbinary.logic.string.StringMaker import StringMaker
# from org.allbinary.logic.string.StringUtil import StringUtil
# from org.allbinary.media.image.CanvasExpandUtil import CanvasExpandUtil
# from org.allbinary.media.image.CanvasTrimUtil import CanvasTrimUtil
# from org.allbinary.media.image.ImageProcessorInput import ImageProcessorInput
# from org.allbinary.media.image.ImageStrings import ImageStrings
# from org.allbinary.string.CommonPhoneStrings import CommonPhoneStrings
# from org.allbinary.string.CommonSeps import CommonSeps
# from org.allbinary.string.CommonStrings import CommonStrings
# from java.awt.event.ActionEvent import ActionEvent
# from java.awt.event.ActionListener import ActionListener
# from javax.swing.GroupLayout import GroupLayout
# from javax.swing.JButton import JButton
# from javax.swing.JCheckBox import JCheckBox
# from javax.swing.JLabel import JLabel
# from javax.swing.JTextField import JTextField
# from javax.swing.LayoutStyle import LayoutStyle


